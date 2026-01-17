import gradio as gr
from models.spam_model import train_spam_model
from models.message_type_model import train_message_type_model
from services.predictor import predict_spam, predict_message_type

spam_model, spam_vectorizer, _ = train_spam_model("data/emails.csv")
type_model, type_vectorizer, _ = train_message_type_model("data/email_type_dataset.csv")

def classify_email(text):
    spam = predict_spam(text, spam_model, spam_vectorizer)
    msg_type = predict_message_type(text, type_model, type_vectorizer)
    return spam, msg_type

interface = gr.Interface(
    fn=classify_email,
    inputs=gr.Textbox(lines=8, label="Email Content"),
    outputs=[
        gr.Textbox(label="Spam Prediction"),
        gr.Textbox(label="Message Type")
    ],
    title="Email Spam & Message Type Classifier"
)

interface.launch()
