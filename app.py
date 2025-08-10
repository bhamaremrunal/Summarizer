import openai
import streamlit as st
from youtube_transcript_api import YouTubeTranscriptApi, TranscriptsDisabled

# Set your OpenAI API key
openai.api_key = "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"
def extract_transcript(youtube_url):
    try:
        # Extract the video ID from the YouTube URL
        video_id = youtube_url.split("v=")[1].split("&")[0]
        # Attempt to fetch the transcript
        transcript_data = YouTubeTranscriptApi.get_transcript(video_id)
        
        # Define text_transcript by joining all text from the transcript data
        text_transcript = " ".join([item["text"] for item in transcript_data])
        return text_transcript
    except TranscriptsDisabled:
        st.error("Subtitles are disabled for this video. Please try another video.")
        return None
    except Exception as e:
        st.error(f"Error extracting transcript: {str(e)}")
        return None

def summarize_text(text):
    try:
        # Use OpenAI's new chat-based API to generate a summary
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",  # Updated model
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": f"Summarize the following text in bullet points:\n\n{text}"}
            ],
            max_tokens=250,
            temperature=0.5,
        )
        return response['choices'][0]['message']['content'].strip()
    except Exception as e:
        st.error(f"Error generating summary: {str(e)}")
        return None

# Streamlit App
st.title("YouTube Transcript Summarizer")
youtube_url = st.text_input("Enter YouTube video link:")

if youtube_url:
    # Extract the transcript from the video URL
    text_transcript = extract_transcript(youtube_url)
    if text_transcript:
        st.write("Transcript Extracted Successfully!")
        # Button to generate summary
        if st.button("Generate Summary"):
            summary = summarize_text(text_transcript)
            if summary:
                st.markdown("### Summary:")
                st.write(summary)