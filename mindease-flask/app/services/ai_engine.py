import logging
import os
from dotenv import load_dotenv

load_dotenv()

logger = logging.getLogger(__name__)

GENERAL_FALLBACK = """Thank you for sharing your health concerns. Here are some general wellness steps:

- Stay hydrated, eat balanced meals, and get adequate sleep.
- Try gentle activity and a brief breathing or grounding exercise if appropriate.
- Contact a healthcare professional if symptoms persist, worsen, or concern you.

This is general information, not a diagnosis or a substitute for professional care."""

MENTAL_HEALTH_FALLBACK = """Thank you for sharing how you are feeling. Your experience matters.

- Try one small grounding step, such as slowly naming five things you can see.
- If possible, reach out to someone you trust and let them know what support would help.
- A mental health professional can help you explore ongoing distress.

If you may hurt yourself or someone else, contact local emergency services or a crisis line now."""

METRICS_FALLBACK = "AI analysis is temporarily unavailable. Please review your measurements with a qualified healthcare professional, especially if they are concerning or changing quickly."


class AIEngine:
    """
    AI Engine using Google Gemini API for wellness recommendations
    and health insights based on user input
    """

    def __init__(self):
        self.client = None
        self.model_name = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")
        self.available = False
        try:
            api_key = os.getenv("GEMINI_API_KEY")
            if not api_key:
                return

            from google import genai

            self.client = genai.Client(api_key=api_key)
            self.available = True
        except Exception:
            logger.warning("Gemini AI initialization failed; using fallback guidance.")
            self.available = False

    def _generate_text(self, prompt: str, fallback: str) -> str:
        if not self.available or self.client is None:
            return fallback

        try:
            response = self.client.models.generate_content(
                model=self.model_name,
                contents=prompt,
            )
            generated_text = getattr(response, "text", None)
            return generated_text.strip() if generated_text else fallback
        except Exception:
            logger.warning("Gemini content generation failed; using fallback guidance.")
            return fallback

    def get_wellness_recommendations(
        self, symptoms: str, health_history: str, lifestyle: str
    ) -> str:
        """
        Generate wellness recommendations based on symptoms and health data
        """
        prompt = f"""
        Based on the following information, provide personalized wellness recommendations:
        
        Symptoms: {symptoms}
        Health History: {health_history}
        Lifestyle: {lifestyle}
        
        Please provide:
        1. Initial assessment
        2. Recommended wellness practices
        3. When to seek professional help
        4. Preventive measures
        
        Keep the response concise and practical.
        """

        return self._generate_text(prompt, GENERAL_FALLBACK)

    def get_mental_health_support(
        self, mood: str, stressors: str, coping_methods: str
    ) -> str:
        """
        Generate mental health support and coping strategies
        """
        prompt = f"""
        Based on the following mental health information, provide supportive guidance:
        
        Current Mood: {mood}
        Stressors: {stressors}
        Current Coping Methods: {coping_methods}
        
        Please provide:
        1. Validation and understanding
        2. Evidence-based coping strategies
        3. Mindfulness or relaxation techniques
        4. When to seek professional help
        
        Keep the response warm, supportive, and practical.
        """

        return self._generate_text(prompt, MENTAL_HEALTH_FALLBACK)

    def analyze_health_metrics(self, metrics: dict) -> str:
        """
        Analyze health metrics and provide insights
        """
        metrics_str = "\n".join([f"{k}: {v}" for k, v in metrics.items()])

        prompt = f"""
        Analyze the following health metrics and provide insights:
        
        {metrics_str}
        
        Please provide:
        1. Overall health assessment
        2. Metrics that need attention
        3. Positive indicators
        4. Recommended actions
        
        Be concise and practical.
        """

        return self._generate_text(prompt, METRICS_FALLBACK)
