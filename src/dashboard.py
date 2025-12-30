import streamlit as st
from main import PasswordGenerator, PinGenerator, RandomPasswordGenerator

st.image("/Users/alexhashemi/Documents/Development/AlexApps/Py/password_generator/images/password-generator-banner.png")
st.title(':zap: Password Generator')

option = st.radio(
    'Select the password generator type:',
    ('Pin Code', 'Random Password')
)

if option == 'Pin Code':
    lenght = st.slider('Select the lenght of the pin', 4, 32)
    generator = PinGenerator(lenght)

elif option == 'Random Password':
    lenght = st.slider('Select the lenght of the password', 4, 64)
    number = st.toggle('Include number')
    symbol = st.toggle('Include symbol')
    generator = RandomPasswordGenerator(lenght, number, symbol)

password = generator.generate()
st.write(fr'Your password is `{password}` ')