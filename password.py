import streamlit as st
import random
import string

st.set_page_config(page_title="Password Generator", layout="centered")
st.title("🔒Secure Password Generator")

length = st.slider("Select Length For Your Password", min_value=5, max_value=20, value=12)
include_upper = st.checkbox("Include Uppercase Letters (A-Z)")
include_lower = st.checkbox("Include Lowercase Letters (a-z)")
include_numbers = st.checkbox("Include Numbers (0-9)")
include_symbols = st.checkbox("Include Symbols (!,@,#,$)")

def generate_password (lenght):
    characters = ""

    if include_upper :
        characters += string.ascii_uppercase

    if include_lower:
        characters += string.ascii_lowercase

    if include_numbers:
        characters += string.digits

    if include_symbols:
        characters += string.punctuation

    if characters == "":
        return "Please choose any one type 🔴"

    password = ''.join(random.choice(characters)for _ in range(length))
    return password

def check_strength(password):
    score = 0

    if len (password ) >= 6:
        score +=1
    if any(c.isupper() for c in password):
        score+=1
    if any(c.islower() for c in password):
        score+=1
    if any(c.isdigit()for c in password):
        score+=1
    if any(c in string.punctuation for c in password):
        score+=1

    if score <=2:
        return " Weak 📉, Easily Hackable"          
    elif score==3 or score==4:
        return " Medium ⚠️"
    else:
        return " Strong✅, Nice job "           

if st.button ("Generate a secure password😊"):
    password = generate_password(length)
    st.subheader("Generated Password: ")
    st.code(password)

    if "Please Select" not in password:
        strength = check_strength(password)
        st.write("Password Strength: ",strength)

