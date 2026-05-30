function sendMessage() {

    let input = document.getElementById("userInput");

    let message = input.value.toLowerCase().trim();

    if(message === "")
        return;

    let chatBox = document.getElementById("chat-box");

    chatBox.innerHTML +=
        `<div class="user-message">${message}</div>`;

    let reply = "";

    if(
        message.includes("name") ||
        message.includes("who are you") ||
        message.includes("call you")
    ){
        reply = "My name is RuleBot.";
    }

    else if(
        message.includes("hi") ||
        message.includes("hello") ||
        message.includes("hey")
    ){
        reply = "Hello! How can I help you?";
    }

    else if(
        message.includes("how are you")
    ){
        reply = "I am fine. Thanks for asking!";
    }

    else if(
        message.includes("bye") ||
        message.includes("exit")
    ){
        reply = "Goodbye!";
    }

    else{
        reply = "Sorry, I don't understand.";
    }

    chatBox.innerHTML +=
        `<div class="bot-message">${reply}</div>`;

    input.value = "";

    chatBox.scrollTop = chatBox.scrollHeight;
}
document
.getElementById("userInput")
.addEventListener("keypress", function(event){

    if(event.key === "Enter"){
        sendMessage();
    }

});