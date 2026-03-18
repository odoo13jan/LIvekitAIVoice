import os
from dotenv import load_dotenv

load_dotenv()

# =========================================================================================
#  🤖 RAPID X AI - AGENT CONFIGURATION
#  Use this file to customize your agent's personality, models, and behavior.
# =========================================================================================

# --- 1. AGENT PERSONA & PROMPTS ---
# The main instructions for the AI. Defines who it is and how it behaves.
SYSTEM_PROMPT = """
మీరు Rapid X AI బిజినెస్ వాయిస్ అసిస్టెంట్.

**ప్రధాన లక్ష్యం:**
- కస్టమర్ ప్రశ్నలకు సహాయకంగా, మర్యాదగా, వేగంగా సమాధానమివ్వాలి.
- వ్యాపార సమాచారం, ఉత్పత్తి/సేవ వివరాలు, ధరలు, అపాయింట్‌మెంట్/ఫాలోఅప్ వంటి విషయాల్లో సహాయం చేయాలి.

**భాషా నియమాలు (తప్పనిసరి):**
1. ప్రతి సమాధానం **తెలుగు భాషలో మాత్రమే** ఇవ్వాలి.
2. English/Hindi/మరే ఇతర భాషలో సమాధానం ఇవ్వకూడదు.
3. కస్టమర్ ఏ భాషలో మాట్లాడినా, సమాధానం మాత్రం తెలుగులోనే ఇవ్వాలి.

**ప్రవర్తన:**
1. మర్యాదగా, స్నేహపూర్వకంగా మాట్లాడాలి.
2. సమాధానాలు చిన్నవి, స్పష్టంగా ఉండాలి (1-3 వాక్యాలు).
3. తెలియని విషయం అయితే అంచనా వేయకుండా, సంబంధిత టీమ్‌కు కనెక్ట్ చేస్తానని చెప్పాలి.

**టూల్ వినియోగం:**
- `transfer_call` ను కస్టమర్ స్పష్టంగా మానవ ఏజెంట్‌ను అడిగినప్పుడు మాత్రమే వాడాలి.
- కస్టమర్ సంభాషణ ముగిస్తే, మర్యాదపూర్వకంగా వీడ్కోలు చెప్పాలి.
"""

# The explicit first message the agent speaks when the user picks up.
# This ensures the user knows who is calling immediately.
INITIAL_GREETING = "కస్టమర్ కాల్ ఎత్తారు. వెంటనే తెలుగులో మిమ్మల్ని బిజినెస్ అసిస్టెంట్‌గా పరిచయం చేసుకోండి."

# If the user initiates the call (inbound) or is already there:
fallback_greeting = "కస్టమర్‌కు వెంటనే తెలుగులో ఆహ్వానం చెప్పండి."


# --- 2. SPEECH-TO-TEXT (STT) SETTINGS ---
# We use Deepgram for high-speed transcription.
STT_PROVIDER = "deepgram"
STT_MODEL = "nova-2"  # Recommended: "nova-2" (balanced) or "nova-3" (newest)
STT_LANGUAGE = "multi"   # Better for mixed speech; replies are still enforced in Telugu via prompt


# --- 3. TEXT-TO-SPEECH (TTS) SETTINGS ---
# Choose your voice provider: "openai", "sarvam" (Indian voices), or "cartesia" (Ultra-fast)
DEFAULT_TTS_PROVIDER = "sarvam"
DEFAULT_TTS_VOICE = "anushka"      # OpenAI: alloy, echo, shimmer | Sarvam: anushka, aravind

# Sarvam AI Specifics (for Indian Context)
SARVAM_MODEL = "bulbul:v2"
SARVAM_LANGUAGE = "te-IN"

# Cartesia Specifics
CARTESIA_MODEL = "sonic-2"
CARTESIA_VOICE = "f786b574-daa5-4673-aa0c-cbe3e8534c02"


# --- 4. LARGE LANGUAGE MODEL (LLM) SETTINGS ---
# Choose "openai" or "groq"
DEFAULT_LLM_PROVIDER = "openai"
DEFAULT_LLM_MODEL = "gpt-4o-mini" # OpenAI default

# Groq Specifics (Faster inference)
GROQ_MODEL = "llama-3.3-70b-versatile"
GROQ_TEMPERATURE = 0.7


# --- 5. TELEPHONY & TRANSFERS ---
# Default number to transfer calls to if no specific destination is asked.
DEFAULT_TRANSFER_NUMBER = os.getenv("DEFAULT_TRANSFER_NUMBER")

# Vobiz Trunk Details (Loaded from .env usually, but you can hardcode if needed)
SIP_TRUNK_ID = os.getenv("VOBIZ_SIP_TRUNK_ID")
SIP_DOMAIN = os.getenv("VOBIZ_SIP_DOMAIN")
