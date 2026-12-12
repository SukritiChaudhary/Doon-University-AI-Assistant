
// ==========================================
// DOON UNIVERSITY AI CHATBOT
// FINAL FRONTEND JAVASCRIPT
// ==========================================


// ==========================================
// ELEMENTS
// ==========================================

const chatBox = document.getElementById("chatBox");
const userInput = document.getElementById("userInput");
const sendBtn = document.getElementById("sendBtn");
const typingIndicator = document.getElementById("typingIndicator");
const clearChatBtn = document.getElementById("clearChatBtn");


// ==========================================
// BACKEND URL
// ==========================================

const API_URL = "http://127.0.0.1:5000/chat";


// ==========================================
// STATE
// ==========================================

let isWaitingForResponse = false;


// ==========================================
// INITIALIZATION
// ==========================================

document.addEventListener("DOMContentLoaded", function () {

    setupQuickButtons();

    userInput.focus();

});


// ==========================================
// QUICK BUTTONS
// ==========================================

function setupQuickButtons() {

    const quickButtons =
        document.querySelectorAll(".quick-btn");

    quickButtons.forEach(function (button) {

        button.addEventListener("click", function () {

            const question =
                button.getAttribute("data-question");

            if (question) {

                sendMessage(question);

            }

        });

    });

}


// ==========================================
// SEND MESSAGE
// ==========================================

async function sendMessage(message = null) {

    // Prevent another request while
    // the chatbot is already responding

    if (isWaitingForResponse) {

        return;

    }


    // Get message from input box

    if (message === null) {

        message =
            userInput.value.trim();

    }


    // Don't send empty message

    if (!message) {

        userInput.focus();

        return;

    }


    // Add user's message

    addUserMessage(message);


    // Clear input

    userInput.value = "";


    // Start loading state

    isWaitingForResponse = true;

    setInputState(true);

    showTyping();


    try {

        // ==================================
        // SEND REQUEST TO FLASK BACKEND
        // ==================================

        const response = await fetch(
            API_URL,
            {
                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({
                    message: message
                })
            }
        );


        // ==================================
        // CHECK SERVER RESPONSE
        // ==================================

        if (!response.ok) {

            throw new Error(
                "Server returned error: " +
                response.status
            );

        }


        // ==================================
        // CONVERT RESPONSE TO JSON
        // ==================================

        const data =
            await response.json();


        // Small natural delay

        await delay(350);


        // Hide typing indicator

        hideTyping();


        // ==================================
        // DISPLAY BOT RESPONSE
        // ==================================

        if (
            data &&
            data.reply
        ) {

            addBotMessage(
                data.reply
            );

        } else {

            addBotMessage(
                "Sorry, I couldn't find an answer to that. Please try asking in another way."
            );

        }


    } catch (error) {

        console.error(
            "Doon University Chatbot Error:",
            error
        );


        // Hide typing indicator

        hideTyping();


        // Friendly error message

        addBotMessage(
            "⚠️ Sorry, I couldn't connect to the chatbot server.\n\n" +
            "Please make sure the Flask backend is running and try again."
        );

    }


    // Reset state

    isWaitingForResponse = false;

    setInputState(false);

    userInput.focus();

}


// ==========================================
// ADD USER MESSAGE
// ==========================================

function addUserMessage(message) {

    const messageDiv =
        document.createElement("div");


    messageDiv.className =
        "message user-message";


    messageDiv.innerHTML =
        '<div class="message-content">' +
            escapeHTML(message) +
        '</div>' +

        '<div class="avatar user-avatar">' +
            '👤' +
        '</div>';


    chatBox.appendChild(
        messageDiv
    );


    scrollToBottom();

}


// ==========================================
// ADD BOT MESSAGE
// ==========================================

function addBotMessage(message) {

    const messageDiv =
        document.createElement("div");


    messageDiv.className =
        "message bot-message";


    messageDiv.innerHTML =
        '<div class="avatar bot-avatar">' +
            '🤖' +
        '</div>' +

        '<div class="message-content">' +
            formatBotMessage(message) +
        '</div>';


    chatBox.appendChild(
        messageDiv
    );


    scrollToBottom();

}


// ==========================================
// FORMAT BOT MESSAGE
// ==========================================

function formatBotMessage(message) {

    if (!message) {

        return "";

    }


    // Convert everything to string
    // and escape HTML for safety

    let formatted =
        escapeHTML(
            String(message)
        );


    // ==================================
    // BOLD TEXT
    // Example: **Computer Science**
    // ==================================

    formatted =
        formatted.replace(
            /\*\*(.*?)\*\*/g,
            "<strong>$1</strong>"
        );


    // ==================================
    // HEADINGS
    // ==================================

    formatted =
        formatted.replace(
            /^### (.*?)$/gm,
            "<strong>$1</strong>"
        );


    // ==================================
    // BULLET POINTS
    // ==================================

    formatted =
        formatted.replace(
            /^[-•] (.*?)$/gm,
            "• $1"
        );


    // ==================================
    // NUMBERED POINTS
    // ==================================

    formatted =
        formatted.replace(
            /^(\d+)\. (.*?)$/gm,
            "<strong>$1.</strong> $2"
        );


    // ==================================
    // LINE BREAKS
    // ==================================

    formatted =
        formatted.replace(
            /\n/g,
            "<br>"
        );


    return formatted;

}


// ==========================================
// ESCAPE HTML
// ==========================================

function escapeHTML(text) {

    const div =
        document.createElement("div");


    div.textContent =
        text;


    return div.innerHTML;

}


// ==========================================
// SHOW TYPING
// ==========================================

function showTyping() {

    typingIndicator.classList.remove(
        "hidden"
    );


    scrollToBottom();

}


// ==========================================
// HIDE TYPING
// ==========================================

function hideTyping() {

    typingIndicator.classList.add(
        "hidden"
    );

}


// ==========================================
// INPUT STATE
// ==========================================

function setInputState(disabled) {

    userInput.disabled =
        disabled;


    sendBtn.disabled =
        disabled;


    if (disabled) {

        sendBtn.style.opacity =
            "0.6";

        sendBtn.style.cursor =
            "not-allowed";

    } else {

        sendBtn.style.opacity =
            "1";

        sendBtn.style.cursor =
            "pointer";

    }

}


// ==========================================
// SCROLL TO BOTTOM
// ==========================================

function scrollToBottom() {

    requestAnimationFrame(
        function () {

            chatBox.scrollTop =
                chatBox.scrollHeight;

        }
    );

}


// ==========================================
// DELAY
// ==========================================

function delay(milliseconds) {

    return new Promise(
        function (resolve) {

            setTimeout(
                resolve,
                milliseconds
            );

        }
    );

}


// ==========================================
// CLEAR CHAT
// ==========================================

function clearChat() {

    // Don't clear while bot
    // is responding

    if (isWaitingForResponse) {

        return;

    }


    // ==================================
    // REMOVE ALL CURRENT MESSAGES
    // ==================================

    chatBox.innerHTML = "";


    // ==================================
    // CREATE WELCOME MESSAGE
    // ==================================

    const welcomeMessage =
        document.createElement("div");


    welcomeMessage.className =
        "message bot-message welcome-message";


    welcomeMessage.innerHTML =
        '<div class="avatar bot-avatar">' +
            '🤖' +
        '</div>' +

        '<div class="message-content">' +

            '<h3>' +
                'Hello! 👋' +
            '</h3>' +

            '<p>' +
                "I'm the Doon University AI Assistant." +
            '</p>' +

            '<p>' +
                'I can help you find information about ' +
                'programmes, schools, departments, ' +
                'admissions and university facilities.' +
            '</p>' +

        '</div>';


    chatBox.appendChild(
        welcomeMessage
    );


    // ==================================
    // CREATE QUICK SECTION
    // ==================================

    const quickSection =
        document.createElement("div");


    quickSection.className =
        "quick-section";


    // ==================================
    // QUICK TITLE
    // ==================================

    const quickTitle =
        document.createElement("p");


    quickTitle.className =
        "quick-title";


    quickTitle.textContent =
        "How can I help you today?";


    quickSection.appendChild(
        quickTitle
    );


    // ==================================
    // QUICK BUTTON CONTAINER
    // ==================================

    const quickButtons =
        document.createElement("div");


    quickButtons.className =
        "quick-buttons";


    // ==================================
    // PROGRAMMES BUTTON
    // ==================================

    const programmesButton =
        createQuickButton(
            "🎓",
            "Programmes",
            "Explore UG programmes",
            "How many UG programmes are there?"
        );


    quickButtons.appendChild(
        programmesButton
    );


    // ==================================
    // SCHOOLS BUTTON
    // ==================================

    const schoolsButton =
        createQuickButton(
            "🏫",
            "Schools",
            "View university schools",
            "How many schools are there?"
        );


    quickButtons.appendChild(
        schoolsButton
    );


    // ==================================
    // DEPARTMENTS BUTTON
    // ==================================

    const departmentsButton =
        createQuickButton(
            "📚",
            "Departments",
            "Explore departments",
            "How many departments are there?"
        );


    quickButtons.appendChild(
        departmentsButton
    );


    // ==================================
    // NOTICES BUTTON
    // ==================================

    const noticesButton =
        createQuickButton(
            "📢",
            "Latest Notices",
            "View recent notices",
            "Show me the latest notices"
        );


    quickButtons.appendChild(
        noticesButton
    );


    // ==================================
    // ADD BUTTONS TO SECTION
    // ==================================

    quickSection.appendChild(
        quickButtons
    );


    // ==================================
    // ADD SECTION TO CHAT
    // ==================================

    chatBox.appendChild(
        quickSection
    );


    // ==================================
    // RESET EVERYTHING
    // ==================================

    userInput.value = "";

    isWaitingForResponse =
        false;

    setInputState(false);

    hideTyping();


    // Scroll to top

    chatBox.scrollTop = 0;


    // Focus input

    userInput.focus();

}


// ==========================================
// CREATE QUICK BUTTON
// ==========================================

function createQuickButton(
    icon,
    title,
    description,
    question
) {

    const button =
        document.createElement("button");


    button.className =
        "quick-btn";


    button.setAttribute(
        "data-question",
        question
    );


    // ==================================
    // ICON
    // ==================================

    const iconSpan =
        document.createElement("span");


    iconSpan.className =
        "quick-icon";


    iconSpan.textContent =
        icon;


    // ==================================
    // TEXT CONTAINER
    // ==================================

    const textContainer =
        document.createElement("span");


    textContainer.className =
        "quick-text";


    // ==================================
    // TITLE
    // ==================================

    const strong =
        document.createElement("strong");


    strong.textContent =
        title;


    // ==================================
    // DESCRIPTION
    // ==================================

    const small =
        document.createElement("small");


    small.textContent =
        description;


    // ==================================
    // BUILD BUTTON
    // ==================================

    textContainer.appendChild(
        strong
    );

    textContainer.appendChild(
        small
    );


    button.appendChild(
        iconSpan
    );

    button.appendChild(
        textContainer
    );


    // ==================================
    // BUTTON CLICK
    // ==================================

    button.addEventListener(
        "click",
        function () {

            sendMessage(question);

        }
    );


    return button;

}


// ==========================================
// CLEAR BUTTON EVENT
// ==========================================

clearChatBtn.addEventListener(
    "click",
    function () {

        clearChat();

    }
);


// ==========================================
// SEND BUTTON EVENT
// ==========================================

sendBtn.addEventListener(
    "click",
    function () {

        sendMessage();

    }
);


// ==========================================
// ENTER KEY
// ==========================================

userInput.addEventListener(
    "keydown",
    function (event) {

        if (
            event.key === "Enter" &&
            !event.shiftKey
        ) {

            event.preventDefault();

            sendMessage();

        }

    }
);


// ==========================================
// WINDOW LOAD
// ==========================================

window.addEventListener(
    "load",
    function () {

        userInput.focus();

        scrollToBottom();

    }
);

