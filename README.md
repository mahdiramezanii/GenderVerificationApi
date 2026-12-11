# Gender Verification API

### Face Detection & Gender Classification using Django REST Framework

A web-based application developed with **Python, Django REST Framework, and OpenCV** to detect human faces in images and perform automated gender classification.

The application allows users to upload an image containing one or multiple people, automatically detects faces, analyzes each detected face, and displays the results directly on the processed image with bounding boxes and classification labels.

---

## ✨ Features

- **Image Upload:** Upload images through a simple web interface.
- **Face Detection:** Detect multiple faces in a single image using OpenCV.
- **Gender Classification:** Predict gender categories for detected faces.
- **Image Processing:** Process uploaded images and identify facial regions.
- **Visual Results:** Display detected faces with bounding boxes and classification labels.
- **RESTful Architecture:** Built using Django REST Framework.
- **Simple Interface:** Easy-to-use interface for uploading images and viewing results.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Django | Web application framework |
| Django REST Framework | REST API development |
| OpenCV | Image processing and face detection |
| PyGender-Detector | Gender classification |
| SQLite | Default database |

---

## 🚀 Installation & Setup

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone https://github.com/mahdiramezanii/GenderVerificationApi.git
```

Navigate to the project directory:

```bash
cd GenderVerificationApi
```

### 2. Create a Virtual Environment

**Windows:**

```bash
python -m venv venv
venv\Scripts\activate
```

**Linux / macOS:**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

Install the required Python packages:

```bash
pip install -r requirements.txt
```

### 4. Apply Database Migrations

```bash
python manage.py migrate
```

### 5. Run the Development Server

```bash
python manage.py runserver
```

The application will be available at:

**http://127.0.0.1:8000/**

---

## 📖 Usage

Using the application is straightforward:

1. Open the application in your browser.
2. Navigate to the image upload page:

   `http://127.0.0.1:8000/upload/`

3. Select an image containing one or more faces.
4. Upload the image and let the application process it.
5. View the results, including detected faces, bounding boxes, and corresponding gender classification labels.

The processed image is displayed with visual annotations to make the detection results easier to understand.

---

## 🖼️ Screenshots

Explore the application interface and see how the face detection and gender classification process works.

### 1. Application Interface

![Gender Verification - Application Interface](https://raw.githubusercontent.com/mahdiramezanii/GenderVerificationApi/main/Screenshot%202024-04-12%20at%2001-52-59%20Gender%20Verification%20%E2%80%93%20Django%20REST%20framework.png)

### 2. Face Detection & Gender Classification Results

![Gender Verification - Detection Results](https://raw.githubusercontent.com/mahdiramezanii/GenderVerificationApi/main/Screenshot%202024-04-15%20225239.png)

---

## 📚 References & Documentation

This project uses the following technologies and resources:

- [Django Documentation](https://docs.djangoproject.com/en/stable/)
- [Django REST Framework](https://www.django-rest-framework.org/)
- [OpenCV Documentation](https://docs.opencv.org/)
- [PyGender-Detector](https://github.com/antonpaquin/PyGender-Detector)

---

## ⚠️ Limitations & Disclaimer

Gender classification based on facial images is an automated prediction and should not be considered a reliable determination of a person's actual gender identity.

The accuracy of predictions may vary depending on several factors, including:

- Image quality and resolution.
- Lighting conditions.
- Face orientation and visibility.
- Performance and limitations of the underlying classification model.

This project is intended for educational and experimental purposes.

---

## 📄 License

This project is licensed under the **MIT License**.

See the [LICENSE](https://github.com/mahdiramezanii/GenderVerificationApi/blob/main/LICENSE) file for more information.

---

## 👨‍💻 Author

**Mahdi Ramezani**

- GitHub: [@mahdiramezanii](https://github.com/mahdiramezanii)

---

If you find this project useful, consider giving it a ⭐ on GitHub!

Contributions, suggestions, and feedback are always welcome.
