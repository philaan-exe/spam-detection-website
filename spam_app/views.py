from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_exempt

SPAM_KEYWORDS = [
    'free', 'win', 'winner', 'prize', 'click', 'buy now', 'limited time',
    'subscribe', 'order now', 'risk free', 'urgent', 'offer', 'guarantee',
    'credit', 'cash', 'earn', 'profit', 'cheap', 'gift', 'deal', 'exclusive',
    'trial', 'promo', 'sale', 'bonus', 'winner', 'claim', 'cash', 'urgent',
]

SAFE_KEYWORDS = [
    'hello', 'thanks', 'regards', 'meeting', 'thank you', 'appointment',
    'schedule', 'team', 'project', 'update', 'information', 'report',
    'newsletter', 'notice', 'confirmation', 'invoice', 'receipt', 'delivery',
]

def score_message(message: str) -> float:
    text = message.lower()
    words = set(text.split())
    score = 0.0

    for keyword in SPAM_KEYWORDS:
        if keyword in text:
            score += 1.5

    for keyword in SAFE_KEYWORDS:
        if keyword in text:
            score -= 1.0

    for word in words:
        if word.endswith('!') or word.endswith('!!!'):
            score += 0.5

    if len(text) < 20:
        score += 0.2
    elif len(text) > 200:
        score -= 0.5

    return score

def classify_message(message: str) -> dict:
    score = score_message(message)
    threshold = 2.0
    if score >= threshold:
        return {
            'label': 'Spam',
            'confidence': min(0.99, 0.5 + (score / 10.0)),
            'score': score,
            'reason': 'Message contains spammy terms or sounds like a promotion.'
        }
    return {
        'label': 'Not Spam',
        'confidence': min(0.99, 0.5 + (1.0 - (score / 10.0))),
        'score': score,
        'reason': 'Message content looks normal and contains safe words.'
    }


def home(request):
    return render(request, 'spam_app/home.html')

@require_POST
@csrf_exempt
def analyze_message(request):
    message = request.POST.get('message', '').strip()
    if not message:
        return JsonResponse({
            'error': 'Please enter a message to analyze.'
        }, status=400)

    result = classify_message(message)
    return JsonResponse(result)
