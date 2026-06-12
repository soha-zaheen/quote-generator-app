async function getQuote(){

    const response = await fetch('/quote');
    const data = await response.json();

    document.getElementById('quoteBox').innerHTML = `
        <h3>"${data.quote}"</h3>
        <p>- ${data.author}</p>
    `;

    loadHistory();
}

async function loadHistory(){

    const response = await fetch('/history');
    const quotes = await response.json();

    const history = document.getElementById('history');

    history.innerHTML = '';

    quotes.forEach(q => {

        history.innerHTML += `
            <div class="quote">
                <strong>${q.author}</strong><br>
                ${q.quote}
            </div>
        `;
    });
}

loadHistory();