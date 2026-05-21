import streamlit as st
import requests

# 1. Add some cute headers and text!
st.title("💖 Lagi't lagi, kasama mo ako 💖")
st.write("Hi Love! Nag-skip na ko ng tutorial after the basics. I applied the concept of API sa coding. Pero dahil mahal kita, Akoy Para sa Iyo ang meaning niyan")

# 2. Get the inputs (Streamlit makes these look like web forms)
feelings = st.text_input("How are you feeling today?")
if feelings:
    st.write (f"Feeling {feelings} is valid, lakas maka HR eh no😊. But with all seriousness, lagi't lagi naman natin napaguusapan how we handle our emotions, and know that I am always with youuuu.")

scale = st.slider("On a scale of 1-10, how would you rate this?", 1, 10)
if scale:
    st.write (f"Its important na nagagauge natin yung na ang level ng emotion natin ay {scale}, so we're guided on how we can help it💕")

# 3. Create a button to trigger the quote
if st.button("Just remember! Since gusto mo yung quotes ng Brave"):

    st.write("Fetching something special for you... ✨")

    try:
        response = requests.get("https://zenquotes.io/api/random")
        data = response.json()

        quote_text = data[0]['q']
        author = data[0]['a']

        # st.success puts the text in a nice green box!
        st.success(f'"{quote_text}" \n\n— {author}')

    except Exception as e:
        # A cute fallback message just in case the API fails
        st.error("Oops! The internet is being silly, but just remember: I think you're amazing! ❤️")