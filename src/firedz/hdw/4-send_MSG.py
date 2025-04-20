import os
import smtplib
import tarfile
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.application import MIMEApplication
from get_data import * 
from datetime import datetime

os.chdir("/home/chikhi/SAVE/repositories/NWP-Algerie/HDW")
# Read date
AA, MM, DD, RES, AA_next, MM_next, DD_next, AA_nn ,MM_nn,DD_nn = read_date()
config = load_config()
out_maps = f'maps/{AA}{MM}{DD}.tar.gz'



def create_tar_gz(folder_path):
    try:
        # Get the folder name from the path
        folder_name = os.path.basename(folder_path)
        # Get the parent directory of the folder
        parent_dir = os.path.dirname(folder_path)
        # Create the tar.gz file path
        tar_gz_path = os.path.join(parent_dir, f'{folder_name}.tar.gz')

        # Create the tar.gz file
        with tarfile.open(tar_gz_path, 'w:gz') as tar:
            # Add all files and subdirectories in the folder to the archive
            tar.add(folder_path, arcname=folder_name)
        
        print(f'Tar.gz file created successfully: {tar_gz_path}')
        return tar_gz_path
    except Exception as e:
        print(f'Error creating tar.gz file: {e}')

def send_email(sender_email, receiver_emails, subject, body, password, smtp_server, smtp_port, files_to_attach):
    try:
        for receiver_email in receiver_emails:
            message = MIMEMultipart()
            message["From"] = sender_email
            message["To"] = receiver_email
            message["Subject"] = subject
            message.attach(MIMEText(body, "plain"))

            # Attach the tar.gz file
            for attachment_file in files_to_attach:
                with open(attachment_file, 'rb') as f:
                    attachment = MIMEApplication(f.read())
                    filename = os.path.basename(attachment_file)
                    attachment.add_header('Content-Disposition', 'attachment', filename=filename)
                    message.attach(attachment)

            server = smtplib.SMTP(smtp_server, smtp_port)
            server.starttls()
            server.login(sender_email, password)
            text = message.as_string()
            server.sendmail(sender_email, receiver_email, text)
            server.quit()

        print("Email sent successfully!")
    except Exception as e:
        print(f"An error occurred while sending the email: {e}")

# Example usage:
sender_email = "pnt@meteo.dz"
#receiver_emails = ['w.chikhi@meteo.dz']
receiver_emails = ['w.chikhi@meteo.dz',"n.hassaine@meteo.dz",'r.hamadache@meteo.dz','b.sayah@meteo.dz','chef-equipe@meteo.dz','z.rami@meteo.dz','s.hamadouche@meteo.dz']
subject = f'Feu de Foret (HDW) Du {DD}/{MM}/{AA}'
#body = f"Bonjour,\nVoici le bulletin quotidien des renseignements météorologiques de l'Algérie du {DD}/{MM}/{AA}\nNB: Vueillez remplir les cases vides des stations.\nCordialement"
body=f"Bonjour,\nVeuillez trouver ci-Joint les sorties de l'indice HDW pour la journée du {DD}/{MM}/{AA}\nCordialement, \n ( cet émail a été généré automatiquement avec python3)"
password = "NT2025@$"
smtp_server = "smtp.meteo.dz"
smtp_port = 587

folder_path = f'maps/{AA}{MM}{DD}'  # Specify the folder path here

# Create tar.gz file
tar_gz_file = create_tar_gz(folder_path)

# Send email with attached tar.gz file
if tar_gz_file:
    send_email(sender_email, receiver_emails, subject, body, password, smtp_server, smtp_port, [tar_gz_file])
else:
    print("Failed to create tar.gz file. Email not sent.")


