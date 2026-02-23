def send_mail(send_from, send_to, subject, text, files=None, max_retries=3):
    import smtplib
    from email.mime.multipart import MIMEMultipart
    from email.mime.text import MIMEText
    from email.mime.base import MIMEBase
    from email import encoders
    from email.utils import COMMASPACE, formatdate
    import os        # ← add this
    import time
    import yaml

    assert isinstance(send_to, list)

    with open('config/config.yaml', 'r', encoding="utf-8") as f:
        config = yaml.safe_load(f)

    SERVER = config["smtp_sources"]["smtp_source_1"]["server"]
    PORT = config["smtp_sources"]["smtp_source_1"]["port"]

    msg = MIMEMultipart()
    msg['From'] = send_from
    msg['To'] = COMMASPACE.join(send_to)
    msg['Date'] = formatdate(localtime=True)
    msg['Subject'] = subject

    msg.attach(MIMEText(text,'html', 'utf-8'))
    
    print(msg)
    # handle attachments
    if files:
        # Convert to list if user passes a single string
        if isinstance(files, str):
            files = [files]
    
        for path in files:
            if not os.path.isfile(path):
                print(f"Warning: Attachment not found - {path}")
                continue
    
            try:
                with open(path, "rb") as f:
                    part = MIMEBase("application", "octet-stream")
                    part.set_payload(f.read())
                encoders.encode_base64(part)
                part.add_header("Content-Disposition", f'attachment; filename="{os.path.basename(path)}"')
                msg.attach(part)
                print(f"Attached file: {path}")
            except Exception as e:
                print(f"Failed to attach {path}: {e}")

    for attempt in range(max_retries):
        try:
            smtp = smtplib.SMTP(SERVER, PORT, timeout=10)
            smtp.ehlo()  # Identify to the SMTP server
            smtp.sendmail(send_from, send_to, msg.as_string())
            smtp.close()
            print("Email sent successfully!")
            return  # Exit the function if successful
        except smtplib.SMTPException as e:
            print(f"Attempt {attempt + 1} failed: {e}")
            time.sleep(5)  # Wait for 5 seconds before retrying

    print("Failed to send email after multiple retries.")