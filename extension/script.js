document.getElementById('summarize-btn').addEventListener('click', async () => {
  const [activeTab] = await browser.tabs.query({ active: true, currentWindow: true });
  const outputElement = document.getElementById('output-text');
  const loadingElement = document.getElementById('loading');
  const urlElement = document.getElementById('article-url');

  urlElement.textContent = activeTab.url;
  loadingElement.removeAttribute('hidden');

  outputElement.classList.add('placeholder');
  outputElement.textContent = "Analyzing article with AI...";

  try {
    const response = await fetch('http://127.0.0.1:8000/articles', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ url: activeTab.url })
    });

    const data = await response.json();

    outputElement.classList.remove('placeholder');

    outputElement.innerHTML = snarkdown(data.summary);

  } catch (error) {
    console.error(error);
    outputElement.classList.add('placeholder');
    outputElement.textContent = "Error connecting to the server.";
  } finally {
    loadingElement.setAttribute('hidden', '');
  }
});