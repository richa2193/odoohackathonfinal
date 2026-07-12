from .models import Driver

def get_available_drivers():
    return Driver.objects.filter(status=Driver.Status.AVAILABLE)

def update_driver_status(driver, new_status):
    driver.status = new_status
    driver.save(update_fields=['status'])
    return driver
