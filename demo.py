import streamlit as st
st.set_page_config(page_title="CSS Layout Demo", layout="wide")

st.markdown("""
<style>

.header{
    font-size:100px;
    color: white;

}  

.text{
    font-size:20px;
    font-color:#2A7B9B;
    padding:20px;
    
}
.box{
    width:80px;
    height:30px;
    border:1px solid white;
    font-size:13px;
    box-shadow:0px 10px 15px#2A7B9B;
    font-color:#2A7B9B;
    padding:4px;
    background-color:blue;
    border-radius: 15px;
    text-align:center;

.column {
    font-size:13px;
    width:120px;
    height:30px;
    border:2px solid white;
    text-align:center;
    line-height:30px;
    color:#2A7B9B;
}   
}

                    
            
""", unsafe_allow_html=True)  



col1,spacer, col2, col3, col4,col5 = st.columns([1,5,1,1,1,1])
with col1:
    st.markdown("""
        <div class="column">
        <p>Your Brand</p>
        </div>
    """,unsafe_allow_html=True) 

with col2:
    st.markdown("""
        <div class="column">
        <p>INFO</p>
        </div>
    """,unsafe_allow_html=True) 
    
with col3:
    st.markdown("""
        <div class="column">
        <p>Resources</p>
        </div>
    """,unsafe_allow_html=True) 

with col4:
    st.markdown("""
        <div class="column">
        <p>About us</p>
        </div>
    """,unsafe_allow_html=True)         
with col5:
    st.markdown("""
        <div class="column">
        <p>Contact us</p>
        </div>
    """,unsafe_allow_html=True) 
st.markdown(
    '<div class="header">Design Landing</div>',
    unsafe_allow_html=True
) 

st.markdown("""
    <div class="text">
    <p>it is very easy to learn the code <br>
    everyone should understand the code<br>
    i personally like coding</p>
    </div>
   
        
""", unsafe_allow_html=True) 

st.markdown("""
    <div class="box">
    <div><p>Get started</p></div>
    </div>
""",unsafe_allow_html=True)       
