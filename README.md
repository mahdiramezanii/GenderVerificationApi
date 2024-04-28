به راهنمای پروژه خوش آمدید! 

# تشخیص جنسیت از عکس با استفاده از Django REST

این پروژه یک وب اپلیکیشن ساده است که با استفاده از جنگو و رست فریم ورک، قابلیت تشخیص جنسیت افراد در یک عکس را فراهم می‌کند. با این اپلیکیشن، شما می‌توانید یک تصویر را بارگذاری کنید و سپس جنسیت هر فرد در تصویر را مشاهده کنید.

## نصب و راه‌اندازی

1. **Clone این مخزن:**
   ```bash
   git clone https://github.com/mahdiramezanii/GenderVerificationApi
   ```

2. **وارد محیط مجازی شوید:**
   ```bash
   cd your_project
   python -m venv venv
   source venv/bin/activate  # برای سیستم‌های لینوکس / macOS
   .\venv\Scripts\activate   # برای ویندوز
   ```

3. **نصب وابستگی‌ها:**
   ```bash
   pip install -r requirements.txt
   ```

4. **اجرای مایگریشن‌ها:**
   ```bash
   python manage.py migrate
   ```

5. **اجرای سرور:**
   ```bash
   python manage.py runserver
   ```

حالا می‌توانید به آدرس `http://localhost:8000/` بروید و از ویژگی‌های اپلیکیشن استفاده کنید.

## استفاده

1. **بارگذاری تصویر:**
   رفته به آدرس `http://localhost:8000/upload/` و تصویر مورد نظر را بارگذاری کنید.

2. **تشخیص جنسیت:**
   پس از بارگذاری تصویر، اپلیکیشن به طور خودکار شروع به تشخیص چهره‌ها و جنسیت آنها می‌کند.

3. **نمایش نتایج:**
   پس از پردازش تصویر، نتایج تشخیص جنسیت بر روی صفحه نمایش داده می‌شود. همچنین عکس نهایی با مشخص شدن جنسیت هر فرد به همراه علامت گذاری بر روی چهره‌ها نمایش داده می‌شود.

## منابع

برای ایجاد این پروژه، از منابع زیر استفاده شده است:

- Django: [لینک داکیومنتیشن](https://docs.djangoproject.com/en/stable/)
- Django Rest Framework: [لینک داکیومنتیشن](https://www.django-rest-framework.org/)
- OpenCV: [لینک داکیومنتیشن](https://docs.opencv.org/)
- Python Gender Detector Library: [لینک مخزن](https://github.com/antonpaquin/PyGender-Detector)

## مجوز

این پروژه تحت مجوز [MIT License](LICENSE) منتشر شده است. برای جزئیات بیشتر، لطفاً فایل لایسنس را مطالعه کنید.

اگر سوال یا بازخوردی دارید، لطفاً با من تماس بگیرید. امیدوارم که از استفاده از این پروژه لذت ببرید!
<h1>پیاده سازی  </h1>


<img src="https://raw.githubusercontent.com/mahdiramezanii/GenderVerificationApi/main/Screenshot%202024-04-12%20at%2001-52-59%20Gender%20Verification%20%E2%80%93%20Django%20REST%20framework.png?token=GHSAT0AAAAAACNEZ3Q7ZN4XJR2NQSWI5IWSZROSN5A">

<br>
<img src="https://raw.githubusercontent.com/mahdiramezanii/GenderVerificationApi/main/Screenshot%202024-04-15%20225239.png?token=GHSAT0AAAAAACNEZ3Q67JKMOFA3VSMVD5TGZROSN6Q">

