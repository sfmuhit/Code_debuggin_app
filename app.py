import streamlit as st 
from PIL import Image
from api_calling import explaination_generator,solution_generator

st.title("AI code debugger APP")
st.markdown("Upload Upto 3 images to generate Note summary and quizzes")
st.divider()

with st.sidebar:
    st.header("Controls")
    images = st.file_uploader(
        "Upload the photos of your note",
        type=['jpg','jpeg','png'],
        accept_multiple_files = True
    )
    pil_images = []
    for img in images:
        pil_img = Image.open(img)
        pil_images.append(pil_img)
    if images:
        if len(images)>3:
            st.error("Upload at max 3 images")
        else:
            st.subheader("Uploaded Images")
            col = st.columns(len(images))
            for i,img in enumerate(images):
                with col[i]:
                    st.image(img)
    selected_option = st.selectbox(
        "Enter what you want to do:",
        ("Hints","Solution with code","Hints and Solution"), 
        index = None
    )
    pressed = st.button("Debug code")
if pressed:
    if not images:
        st.error("You must upload 1 image")
    if not selected_option:
        st.error("You must select what you want to do")
    if images and selected_option:
        # error explain 
        if (selected_option == "Hints") or (selected_option== "Hints and Solution"):
            with st.container(border = True):
                st.subheader("Explainatiion of the code")
                with st.spinner("AI is writing your explaination!"):
                    generate_explanation = explaination_generator(pil_images)
                    st.markdown(generate_explanation)
        #
        if (selected_option=="Solution with code") or (selected_option== "Hints and Solution"):  
            st.subheader("The solution is:")
            with st.spinner("AI is writing you solution"):
                solution = solution_generator(pil_images)
                st.markdown(solution)





    