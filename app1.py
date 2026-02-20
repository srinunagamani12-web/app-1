import streamlit as st
from datetime import date

st.set_page_config(page_title="Mehandie Studio", layout="wide")

# Sidebar Navigation
st.sidebar.title("🌿 Mehandie Studio")
page = st.sidebar.radio("Navigate", ["Home", "Gallery", "Book Appointment", "Contact"])

# ---------------- HOME ----------------
if page == "Home":
    st.title("🌸 Welcome to Mehandie Studio")
    st.image("https://images.unsplash.com/photo-1604926243898-4f5a1dcbadf2", use_container_width=True)
    st.markdown("""
    ### Professional Mehendi Artist
    
    ✨ Bridal Mehendi  
    ✨ Party Designs  
    ✨ Traditional & Arabic Styles  
    ✨ Custom Designs  

    Book your appointment today!
    """)

# ---------------- GALLERY ----------------
elif page == "Gallery":
    st.title("📸 Mehendi Designs Gallery")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.image("https://images.unsplash.com/photo-1598514982543-1dfc6e9efc68", caption="Bridal Mehendi")
    with col2:
        st.image("https://images.unsplash.com/photo-1626102046021-5dbecf66da68", caption="Arabic Design")
    with col3:
        st.image("https://images.unsplash.com/photo-1616432043562-3679b57fa54d", caption="Traditional Design")

# ---------------- BOOKING ----------------
elif page == "Book Appointment":
    st.title("📅 Book Your Mehendi Appointment")
    
    name = st.text_input("Full Name")
    phone = st.text_input("Phone Number")
    booking_date = st.date_input("Select Date", min_value=date.today())
    design_type = st.selectbox("Design Type", ["Bridal", "Arabic", "Traditional", "Custom"])
    notes = st.text_area("Additional Notes")
    
    if st.button("Submit Booking"):
        if name and phone:
            st.success("🎉 Booking Submitted Successfully!")
            st.write("We will contact you shortly.")
        else:
            st.error("Please fill all required fields.")

# ---------------- CONTACT ----------------
elif page == "Contact":
    st.title("📞 Contact Us")
    st.markdown("""
    📍 Location: Your City Name  
    📞 Phone: +91-XXXXXXXXXX  
    📧 Email: your@email.com  
    📸 Instagram: @yourmehendi
    """)