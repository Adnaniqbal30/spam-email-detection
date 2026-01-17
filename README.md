# Spam Email Detection and Email Type Classification System

This project is a Python-based machine learning application that:
- Detects whether an email is Spam or Ham
- Fetches recent emails from a Gmail inbox in real time
- Classifies the type of email (such as personal, work, or promotional)
- Provides a user-friendly Gradio-based web interface

The system is built using the Naive Bayes algorithm and demonstrates real-world email analysis.

---

## Features

- Spam vs Ham classification using machine learning
- Email type classification using TF-IDF and Naive Bayes
- Real-time fetching of the latest 10 emails from Gmail
- Classification of fetched emails for spam status and message type
- Interactive web interface using Gradio
- Modular and clean project structure

---

## Technologies Used

- Python
- Pandas
- Scikit-learn
- Gradio
- Gmail IMAP

---

## Project Structure

spam-email-detection/
├── models/
│   ├── spam_model.py
│   └── message_type_model.py
├── services/
│   ├── predictor.py
│   └── gmail_reader.py
├── app.py
├── README.md
├── requirements.txt

---

## How It Works

1. The spam detection model is trained using a labeled email dataset.
2. A separate model is trained to classify the email message type.
3. Users can enter email content manually or fetch recent Gmail emails.
4. The system predicts spam/ham and the email type.
5. Results are displayed using the Gradio web interface.

---

## Dataset Information

The project uses publicly available datasets for spam detection and email type classification.
Datasets are not included in this repository due to privacy and size considerations.

---

## How to Run

1. Install required libraries:
pip install -r requirements.txt

2. Run the application:
python app.py

3. Open the Gradio link shown in the terminal.

---

## Author

Adnan Iqbal
