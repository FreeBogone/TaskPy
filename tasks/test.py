from utils import email as email

def run(params):
    message = params["message"]
    print(message)

    email.send_mail('TEST@taskpy.com', ['bo.truelove@aesc-group.com'], 'Test', message)
    