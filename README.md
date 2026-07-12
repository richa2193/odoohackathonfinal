# TransitOps — Advanced Fleet Management Portal

TransitOps is a modern, responsive, and glassmorphism-designed Fleet Management dashboard built with Django 6. It features multi-theme customization, OTP-based secure email registration, and 5 distinct role-based portals for comprehensive fleet operations, safety compliance, and financial analysis.

---

## 🚀 Key Features

### 1. Dynamic Premium Styling & Themes
- **Glassmorphism Design**: Sleek modern styling with translucent elements, smooth gradients, and interactive cards.
- **🎨 Accent Color Cycling**: A topbar palette button lets users cycle instantly through 8 dynamic colors (Blue, Purple, Teal, Rose, Amber, Green, Cyan, Pink) without reload.
- **Toggle Light/Dark Mode**: Fully supported dark and light themes that persist across sessions using `localStorage`.

### 2. OTP Authentication & Registration
- **Email verification**: New users must sign up with a valid email. Upon registration, a 6-digit OTP code is emailed (and printed to console logs during local development).
- **Protected Portal**: Access to all management metrics is restricted to authenticated and active users.
- **Email-Based login**: Fully integrated login matching credentials with email addresses.

### 3. Role-Based Dashboards and Permissions
Access is strictly divided into five core business roles:
- **Admin**: Has full configuration access, including standard Django database admin tools.
- **Fleet Manager**: Oversees operational metrics, vehicle availability, active trips, and financial cost trend lines.
- **Safety Officer**: Focuses on inspection pipelines, vehicle statuses (available vs in shop), active maintenance tasks, and safety auditing. Completely blocked from cost and expense details.
- **Financial Analyst**: Evaluates operational costs, cost-per-month trends, category expenditures, fuel logs, and expense tables. Has access to fleet CSV data export, but blocked from editing operational data.
- **Driver**: A minimal mobile-friendly portal allowing drivers to view assigned trips, report maintenance issues, and log fuel fill-ups.

---

## 🛠️ Project Setup & Installation

### Prerequisites
- Python 3.10+
- Django 6+

### Installation Steps

1. **Clone the Repository**
   ```bash
   git clone <repository_url>
   cd odoohackathonfinal
   ```

2. **Activate Virtual Environment**
   - Windows (PowerShell):
     ```powershell
     .\myenv\Scripts\activate
     ```
   - Linux/macOS:
     ```bash
     source myenv/bin/activate
     ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment Variables Configuration**
   Create a `.env` file in the root folder and add your Gmail SMTP credentials for OTP deliveries:
   ```env
   EMAIL_HOST_USER=your_email@gmail.com
   EMAIL_HOST_PASSWORD=your_app_password
   ```

5. **Apply Migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

6. **Start the Application**
   ```bash
   python manage.py runserver
   ```
   Open [http://127.0.0.1:8000/](http://127.0.0.1:8000/) in your web browser.

---

## 📂 Tech Stack
- **Backend Framework**: Django 6.0 (MTV)
- **Database**: SQLite3
- **Frontend Framework**: HTML5, Vanilla CSS, JS (Local Storage persistence)
- **Charting Engine**: Chart.js 4.4
- **Iconographies**: FontAwesome 6


Live Link - TransitOps.pythonanywhere.com
