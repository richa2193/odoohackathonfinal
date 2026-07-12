from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout, get_user_model
from django.contrib import messages
from django.views import View
from django.core.mail import send_mail
from django.conf import settings
from .models import OTPVerification

User = get_user_model()

class RegisterView(View):
    def get(self, request):
        if request.user.is_authenticated:
            return redirect('/')
        return render(request, 'accounts/register.html')

    def post(self, request):
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        role = request.POST.get('role')

        if User.objects.filter(email__iexact=email).exists() or User.objects.filter(username__iexact=email).exists():
            messages.error(request, 'An account with this email already exists.')
            return render(request, 'accounts/register.html')

        # Create inactive user
        user = User.objects.create_user(
            username=email,
            email=email,
            password=password,
            first_name=first_name,
            last_name=last_name,
            role=role,
            is_active=False
        )
        
        # Add to matching group if needed
        from django.contrib.auth.models import Group
        group_name = dict(User.Role.choices).get(role)
        if group_name:
            group, _ = Group.objects.get_or_create(name=group_name)
            user.groups.add(group)

        # Generate OTP
        otp = OTPVerification.objects.create(user=user)
        
        # Send Email (prints to console in dev mode)
        send_mail(
            subject='TransitOps - Verify Your Account',
            message=f'Hello {first_name},\n\nYour OTP code to verify your account is: {otp.code}\n\nThis code will expire in 10 minutes.',
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[user.email],
            fail_silently=True,
        )
        
        # Store user id in session for OTP verification
        request.session['pre_otp_user_id'] = user.id
        messages.success(request, 'Account created! An OTP has been sent to your email to verify your account.')
        return redirect('/verify-otp/')


class LoginView(View):
    def get(self, request):
        if request.user.is_authenticated:
            return redirect('/')
        return render(request, 'accounts/login.html')

    def post(self, request):
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user_by_email = User.objects.filter(email=username).first()
        if user_by_email:
            username = user_by_email.username

        user = authenticate(request, username=username, password=password)
        if user is not None:
            if not user.is_active:
                # If they somehow skipped OTP
                request.session['pre_otp_user_id'] = user.id
                otp = OTPVerification.objects.create(user=user)
                send_mail(
                    subject='TransitOps - Verify Your Account',
                    message=f'Hello {user.first_name},\n\nYour OTP code to verify your account is: {otp.code}\n\nThis code will expire in 10 minutes.',
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[user.email],
                    fail_silently=True,
                )
                messages.warning(request, 'Your account is not verified. A new OTP has been sent to your email.')
                return redirect('/verify-otp/')

            # Log the user in directly
            login(request, user)
            role = user.get_role_display()
            messages.success(request, f'Welcome back, {user.first_name}! Logged in as {role}.')
            return redirect('/')
        else:
            messages.error(request, 'Invalid credentials. Please try again.')
            return render(request, 'accounts/login.html')


class VerifyOTPView(View):
    def get(self, request):
        if 'pre_otp_user_id' not in request.session:
            return redirect('/login/')
        return render(request, 'accounts/verify_otp.html')

    def post(self, request):
        if 'pre_otp_user_id' not in request.session:
            return redirect('/login/')
            
        code = request.POST.get('otp')
        user_id = request.session.get('pre_otp_user_id')
        
        try:
            # Find a valid unused OTP for this user
            otp = OTPVerification.objects.get(user_id=user_id, code=code, is_used=False)
            if otp.is_valid():
                # Mark as used
                otp.is_used = True
                otp.save()
                
                # Activate User
                user = User.objects.get(id=user_id)
                user.is_active = True
                user.save()
                
                # Clean up session
                del request.session['pre_otp_user_id']
                
                messages.success(request, 'Email verified successfully! You can now log in.')
                return redirect('/login/')
            else:
                messages.error(request, 'This OTP has expired. Please register again to get a new code.')
                return redirect('/register/')
        except OTPVerification.DoesNotExist:
            messages.error(request, 'Invalid OTP code.')
            return render(request, 'accounts/verify_otp.html')


class LogoutView(View):
    def get(self, request):
        logout(request)
        messages.success(request, 'You have been successfully logged out.')
        return redirect('/login/')
