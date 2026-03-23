import streamlit as st
from youtube_transcript_api import YouTubeTranscriptApi

st.title("YouTube AI Transcript Viewer")

url = st.text_input("https://www.youtube.com/watch?v=aircAruvnKk")

def get_video_id(url):
    return url.split("v=")[-1]

if st.button("Get Transcript"):
    if url:
        try:
            video_id = get_video_id(url)

            api = YouTubeTranscriptApi()
            transcript = api.fetch(video_id)

            text = ""
            for i in transcript:
                text += i.text + " "

            st.write("Transcript Loaded")
            st.write(text[:1000])

        except Exception as e:
            st.error("Error fetching transcript")
            st.write(e)
