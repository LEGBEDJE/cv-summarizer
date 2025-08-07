
const form = document.getElementById('cv-form');
const resultDiv = document.getElementById('result');
const summaryPre = document.getElementById('summary');

form.addEventListener('submit', async (e) => {
    e.preventDefault();

    const formData = new FormData(form);
    const cv = {
        text: formData.get('text'),
    };

    const response = await fetch('/summarize', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify(cv),
    });

    const data = await response.json();

    summaryPre.textContent = data.summary;
    resultDiv.style.display = 'block';
});
