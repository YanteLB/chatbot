

/*------------------------------Getting the elements we need------------------------------*/

const chat_area = document.getElementById('chat-area');
const user_input = document.getElementById('user-input');
const send_btn = document.getElementById('send-btn');


function appendMessage(message, sender) {
const msg_div = document.createElement("div");
if (sender === 'user') msg_div.id = "user-chat";
else msg_div.id = "model-chat"

const textBuble = document.createElement("p")
textBuble.textContent = message

msg_div.appendChild(textBuble)
chat_area.appendChild(msg_div)

chat_area.scrollTop = chat_area.scrollHeight //to auto scroll to th buttom
}


/*------------------------------Adding event listener to the send button------------------------------*/
send_btn.addEventListener('click', sendMessage);

/*------------------------------Adding event listener to the user input field to send message on Enter key press------------------------------*/
user_input.addEventListener('keypress', function(event) {
    if (event.key === 'Enter') {
        sendMessage(); // Call the function to send the message
   }
});

/*------------------------------Function to send the message------------------------------*/
async function sendMessage()
{
    const user_msg = user_input.value.trim();
    if (!user_msg)  return; // Don't send empty messages
    
    appendMessage(user_msg, 'user'); // Append the user's message to the chat area
    user_input.value = ''; // Clear the input field 
    send_btn.disabled = true; // Disable the send button while waiting for the response

    /*------------Send the message to the backend and get the response-----------------*/
    try {
        const response = await fetch('http://localhost:8000/chat/', 
            {
                method: 'POST',
                headers: 
                {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ role: "user",content: user_msg })
            }
        ); // Send the message to the backend
        const data = await response.json();
        appendMessage(data.content, data.role)

        // Process the message (e.g., display it in the chat area)
    } catch (error) {
        console.error('Error sending message:', error);
    } finally {
        send_btn.disabled = false; // Re-enable the send button
    }
}


