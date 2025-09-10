import os
from elevenlabs.client import ElevenLabs
from elevenlabs.core.api_error import ApiError

# ✅ Use your provided API key
client = ElevenLabs(api_key="sk_56b2a1f1064fa9789ccde3cde15a9e180d20e19206d715fe")

def text_to_speech_file(text, voice_id):
    # Create directory for saving audio
    folder_path = os.path.join("user_uploads", voice_id)
    os.makedirs(folder_path, exist_ok=True)
    save_file_path = os.path.join(folder_path, "audio.mp3")

    try:
        # Call ElevenLabs API
        response = client.text_to_speech.convert(
            voice_id=voice_id,
            model_id="eleven_monolingual_v1",
            text=text
        )

        # Save audio chunks to file
        with open(save_file_path, "wb") as f:
            for chunk in response:
                f.write(chunk)

        print(f"✅ Audio saved at {save_file_path}")

    except ApiError as e:
        print("❌ Error:", e)


# 🔍 First check if the key works by listing voices
try:
    voices = client.voices.get_all()
    print("Available voices:")
    for v in voices.voices:
        print(f"   {v.voice_id} - {v.name}")

    # Now try generating audio with a known voice (Antoni)
    text_to_speech_file(
        "Hey I am a good boy and it's the python course",
        "EXAVITQu4vr4xnSDxMaL"   # You can replace with any voice_id from the list above
    )

except ApiError as e:
    print("❌ API Key problem:", e)
