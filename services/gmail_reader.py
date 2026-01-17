import imaplib
import email
from email.header import decode_header

def fetch_latest_emails(user, password, limit=10):
    imap = imaplib.IMAP4_SSL("imap.gmail.com")
    imap.login(user, password)
    imap.select("inbox")

    _, messages = imap.search(None, "ALL")
    email_ids = messages[0].split()[-limit:]

    emails = []

    for eid in email_ids:
        _, msg_data = imap.fetch(eid, "(RFC822)")
        for response in msg_data:
            if isinstance(response, tuple):
                msg = email.message_from_bytes(response[1])
                subject, encoding = decode_header(msg["Subject"])[0]
                if isinstance(subject, bytes):
                    subject = subject.decode(encoding or "utf-8", errors="ignore")

                body = ""
                if msg.is_multipart():
                    for part in msg.walk():
                        if part.get_content_type() == "text/plain":
                            body = part.get_payload(decode=True).decode(errors="ignore")
                            break
                else:
                    body = msg.get_payload(decode=True).decode(errors="ignore")

                emails.append({"subject": subject, "body": body})

    imap.logout()
    return emails
