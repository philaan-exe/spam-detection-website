document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('spam-form');
    const messageInput = document.getElementById('message');
    const resultCard = document.getElementById('result-card');
    const resultLabel = document.getElementById('result-label');
    const resultConfidence = document.getElementById('result-confidence');
    const resultReason = document.getElementById('result-reason');
    const resultScore = document.getElementById('result-score');

    form.addEventListener('submit', async (event) => {
        event.preventDefault();
        const message = messageInput.value.trim();

        if (!message) {
            resultLabel.textContent = 'Error';
            resultReason.textContent = 'Please enter a message to analyze.';
            resultConfidence.textContent = '';
            resultScore.textContent = '';
            resultCard.classList.remove('hidden');
            resultCard.classList.add('spam');
            return;
        }

        const formData = new FormData();
        formData.append('message', message);

        try {
            const response = await fetch('/analyze/', {
                method: 'POST',
                body: formData,
            });

            if (!response.ok) {
                const errorData = await response.json();
                throw new Error(errorData.error || 'Unable to analyze message.');
            }

            const data = await response.json();
            resultLabel.textContent = data.label;
            resultConfidence.textContent = `Confidence: ${(data.confidence * 100).toFixed(0)}%`;
            resultReason.textContent = data.reason;
            resultScore.textContent = data.score.toFixed(2);
            resultCard.classList.remove('hidden');
            resultCard.classList.toggle('spam', data.label === 'Spam');
            resultCard.classList.toggle('not-spam', data.label === 'Not Spam');
        } catch (err) {
            resultLabel.textContent = 'Error';
            resultReason.textContent = err.message;
            resultConfidence.textContent = '';
            resultScore.textContent = '';
            resultCard.classList.remove('hidden');
            resultCard.classList.add('spam');
        }
    });
});
