// SEND MESSAGE
async function sendMessage(){

    let msg = document.getElementById('message').value;

    if(msg.trim() === '') return;

    addChat('user', msg);

    document.getElementById('message').value = '';

    let response = await fetch('/ask', {
        method: 'POST',
        headers: {
            'Content-Type':'application/json'
        },
        body: JSON.stringify({message: msg})
    });

    let data = await response.json();

    addChat('bot', data.response);

    loadHistory();
}


// ADD CHAT
function addChat(sender, text){

    let chat = document.getElementById('chat');

    let p = document.createElement('p');

    p.className = sender;

    if(sender === 'user'){
        p.innerText = 'You: ' + text;
    }
    else{
        p.innerText = 'AI: ' + text;
    }

    chat.appendChild(p);

    chat.scrollTop = chat.scrollHeight;
}


// LOAD HISTORY
async function loadHistory(){

    let response = await fetch('/history');

    let data = await response.json();

    let history = document.getElementById('history-list');

    history.innerHTML = '';

    data.reverse().forEach(chat => {

        let div = document.createElement('div');

        div.innerText = chat.message;

        div.style.padding = '10px';
        div.style.margin = '10px 0';
        div.style.background = '#111';
        div.style.borderRadius = '10px';
        div.style.cursor = 'pointer';

        history.appendChild(div);
    });
}

loadHistory();


// VOICE INPUT
function recordVoice(){

    if(!('webkitSpeechRecognition' in window)){
        alert('Browser does not support voice recognition');
        return;
    }

    let recognition = new webkitSpeechRecognition();

    recognition.lang = 'en-US';

    recognition.onresult = function(event){

        let speech = event.results[0][0].transcript;

        document.getElementById('message').value = speech;

        sendMessage();
    }

    recognition.start();
}