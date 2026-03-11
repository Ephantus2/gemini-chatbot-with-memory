from google import genai
from django.conf import settings
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
import os

client = genai.Client(api_key=settings.API_KEY)

def load_university_data():
    path = os.path.join(
        os.path.dirname(__file__),
        "knowledge",
        "university_info.md"
    )
    
    with open(path, "r", encoding="utf-8") as file:
        return file.read()
    
UNIVERSITY_DATA = load_university_data()

class ChatbotAPIView(APIView):
    def post(self, request):
        message = request.data.get("message")
        
        if not message:
            return Response(
                {
                    "error": "Message is required"
                },
                status = status.HTTP_400_BAD_REQUEST
            )
            
        try:
            prompt = f"""
            You are a university assistant chatbot. Answer ONLY using the university information below. If the question is not related to the university, reply with: "I can only answer questions related to this university." University Information: {UNIVERSITY_DATA} Student Question: {message}
            """
            response = client.models.generate_content(
                model="gemini-3-flash-preview",
                contents=prompt
            )
            
            return Response({
                "reply": response.text
            })
        except Exception as e:
            return Response(
                {
                    "error": str(e)
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )