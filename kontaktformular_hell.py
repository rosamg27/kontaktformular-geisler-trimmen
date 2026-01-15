import streamlit as st
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
import re

# Seitenkonfiguration
st.set_page_config(
    page_title="Kontakt - Geisler . Trimmel",
    page_icon="🏛️",
    layout="centered"
)

# Helles, elegantes CSS
st.markdown("""
    <style>
    /* Hauptcontainer */
    .main {
        background-color: #f5f5f5;
        padding: 0;
    }
    
    .block-container {
        padding: 4rem 2rem;
        max-width: 700px;
    }
    
    /* Typography */
    h1 {
        font-family: 'Helvetica Neue', Arial, sans-serif;
        font-size: 3rem;
        font-weight: 300;
        color: #333333;
        margin-bottom: 0.3rem;
        letter-spacing: 2px;
    }
    
    .tagline {
        font-family: 'Helvetica Neue', Arial, sans-serif;
        font-size: 0.95rem;
        color: #888888;
        font-style: italic;
        letter-spacing: 1px;
        margin-bottom: 4rem;
    }
    
    h2 {
        font-family: 'Helvetica Neue', Arial, sans-serif;
        font-size: 1.5rem;
        font-weight: 300;
        color: #333333;
        margin-top: 3rem;
        margin-bottom: 2rem;
        font-style: italic;
    }
    
    /* Formular Elemente */
    .stTextInput>div>div>input, 
    .stTextArea>div>div>textarea,
    .stSelectbox>div>div>select {
        background-color: #ffffff;
        border: 1px solid #cccccc;
        border-radius: 0;
        padding: 0.85rem 1rem;
        font-size: 15px;
        color: #333333;
        font-family: 'Helvetica Neue', Arial, sans-serif;
    }
    
    .stTextInput>div>div>input:focus,
    .stTextArea>div>div>textarea:focus,
    .stSelectbox>div>div>select:focus {
        border-color: #999999;
        background-color: #fafafa;
        box-shadow: none;
    }
    
    .stTextInput>div>div>input::placeholder,
    .stTextArea>div>div>textarea::placeholder {
        color: #bbbbbb;
    }
    
    /* Labels */
    label {
        font-family: 'Helvetica Neue', Arial, sans-serif;
        font-size: 0.85rem;
        color: #666666;
        font-weight: 300;
        letter-spacing: 0.5px;
    }
    
    /* Button */
    .stButton>button {
        background-color: #333333;
        color: #ffffff;
        font-size: 14px;
        font-weight: 300;
        letter-spacing: 1px;
        padding: 0.9rem 3rem;
        border-radius: 0;
        border: none;
        width: auto;
        margin-top: 2rem;
        transition: all 0.3s;
        font-family: 'Helvetica Neue', Arial, sans-serif;
    }
    
    .stButton>button:hover {
        background-color: #555555;
    }
    
    /* Checkbox */
    .stCheckbox {
        color: #666666;
    }
    
    .stCheckbox label {
        color: #666666;
        font-size: 0.85rem;
    }
    
    /* Kontaktinfo Box */
    .contact-box {
        background-color: #e8e8e8;
        border-left: 2px solid #cccccc;
        padding: 2rem 2rem;
        margin-bottom: 3rem;
        font-family: 'Helvetica Neue', Arial, sans-serif;
    }
    
    .contact-box h3 {
        font-size: 1.1rem;
        font-weight: 300;
        color: #333333;
        margin-bottom: 1.5rem;
        font-style: italic;
    }
    
    .contact-box p {
        font-size: 0.9rem;
        color: #555555;
        margin: 0.4rem 0;
        line-height: 1.6;
    }
    
    .contact-box a {
        color: #555555;
        text-decoration: none;
    }
    
    .contact-box a:hover {
        color: #333333;
    }
    
    /* Success Message */
    .success-message {
        background-color: #e8f5e9;
        border-left: 3px solid #66bb6a;
        padding: 1.5rem;
        margin: 2rem 0;
        color: #333333;
    }
    
    .success-message h3 {
        color: #2e7d32;
        font-size: 1.1rem;
        margin-bottom: 0.5rem;
        font-weight: 300;
    }
    
    /* Divider */
    hr {
        border: none;
        border-top: 1px solid #dddddd;
        margin: 3rem 0;
    }
    
    /* Footer */
    .footer {
        text-align: center;
        color: #999999;
        font-size: 0.8rem;
        margin-top: 3rem;
        font-family: 'Helvetica Neue', Arial, sans-serif;
    }
    
    /* Streamlit spezifisch */
    [data-testid="stAppViewContainer"] {
        background-color: #f5f5f5;
    }
    
    [data-testid="stHeader"] {
        background-color: #f5f5f5;
    }
    
    [data-testid="stToolbar"] {
        display: none;
    }
    
    /* Select Dropdown */
    .stSelectbox>div>div>select option {
        background-color: #ffffff;
        color: #333333;
    }
    
    /* Error Messages */
    .stAlert {
        background-color: #ffebee;
        color: #c62828;
        border-left: 3px solid #e57373;
    }
    </style>
    """, unsafe_allow_html=True)

# Validierungsfunktionen
def validate_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def validate_phone(phone):
    pattern = r'^[\+]?[(]?[0-9]{1,4}[)]?[-\s\.]?[(]?[0-9]{1,4}[)]?[-\s\.]?[0-9]{1,9}$'
    return re.match(pattern, phone) is not None

# Header
st.markdown("<h1>Geisler . Trimmel</h1>", unsafe_allow_html=True)
st.markdown("<p class='tagline'>creating hospitality</p>", unsafe_allow_html=True)

# Kontaktinformationen
st.markdown("""
    <div class='contact-box'>
        <h3>Kontakt .</h3>
        <p><strong>Büro Brixlegg</strong></p>
        <p>Geisler & Trimmel GmbH</p>
        <p>Mühlbichl 36</p>
        <p>6230 Brixlegg, Österreich</p>
        <p><br></p>
        <p><a href="mailto:office@geisler-trimmel.com">office@geisler-trimmel.com</a></p>
        <p>tel. 0043 . 5337 . 62714</p>
        <p>fax. 0043 . 5337 . 62714 . 20</p>
    </div>
    """, unsafe_allow_html=True)

# Session State
if 'submitted' not in st.session_state:
    st.session_state.submitted = False

# Formular
st.markdown("<h2>Bitte Ihre Anschrift eingeben:</h2>", unsafe_allow_html=True)

with st.form("kontaktformular"):
    
    name = st.text_input("Name", placeholder="")
    
    email = st.text_input("E-Mail", placeholder="")
    
    telefon = st.text_input("Telefonnummer", placeholder="")
    
    firma = st.text_input("Firma / Organisation", placeholder="")
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    interesse = st.selectbox(
        "Interesse",
        ["Bitte auswählen",
         "Einfamilienhaus Neubau",
         "Einfamilienhaus Umbau",
         "Mehrfamilienhaus",
         "Gewerbegebäude",
         "Hotel / Gastronomie",
         "Innenarchitektur",
         "Beratung",
         "Sonstiges"]
    )
    
    nachricht = st.text_area(
        "Ihre Nachricht",
        placeholder="",
        height=120
    )
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    datenschutz = st.checkbox("Ich stimme der Verarbeitung meiner Daten zu")
    
    submitted = st.form_submit_button("Anfrage senden")
    
    if submitted:
        errors = []
        
        if not name or len(name) < 3:
            errors.append("Bitte Namen angeben.")
        
        if not email or not validate_email(email):
            errors.append("Bitte gültige E-Mail-Adresse angeben.")
        
        if not telefon or not validate_phone(telefon):
            errors.append("Bitte gültige Telefonnummer angeben.")
        
        if interesse == "Bitte auswählen":
            errors.append("Bitte Interesse auswählen.")
        
        if not nachricht or len(nachricht) < 10:
            errors.append("Bitte Nachricht angeben (mind. 10 Zeichen).")
        
        if not datenschutz:
            errors.append("Bitte Datenschutzerklärung akzeptieren.")
        
        if errors:
            for error in errors:
                st.error(error)
        else:
            st.session_state.submitted = True
            
            st.markdown("""
                <div class='success-message'>
                    <h3>Nachricht gesendet</h3>
                    <p>Vielen Dank für Ihre Anfrage. Wir melden uns innerhalb von 24 Stunden bei Ihnen.</p>
                </div>
            """, unsafe_allow_html=True)

st.markdown("<hr>", unsafe_allow_html=True)

# Footer
st.markdown("""
    <div class='footer'>
        <p>© 2026 Geisler & Trimmel GmbH</p>
    </div>
""", unsafe_allow_html=True)


# Optional: E-Mail Funktion
def send_email(form_data):
    try:
        smtp_server = "smtp.gmail.com"
        smtp_port = 587
        sender_email = "deine-email@gmail.com"
        sender_password = "dein-passwort"
        receiver_email = "office@geisler-trimmel.com"
        
        message = MIMEMultipart()
        message["From"] = sender_email
        message["To"] = receiver_email
        message["Subject"] = f"Neue Kontaktanfrage von {form_data['name']}"
        
        body = f"""
Neue Kontaktanfrage über Website:

Name: {form_data['name']}
E-Mail: {form_data['email']}
Telefon: {form_data['telefon']}
Firma: {form_data.get('firma', '-')}

Interesse: {form_data['interesse']}

Nachricht:
{form_data['nachricht']}

---
Gesendet: {datetime.now().strftime('%d.%m.%Y um %H:%M Uhr')}
        """
        
        message.attach(MIMEText(body, "plain"))
        
        with smtplib.SMTP(smtp_server, smtp_port) as server:
            server.starttls()
            server.login(sender_email, sender_password)
            server.send_message(message)
        
        return True
    except Exception as e:
        return False
