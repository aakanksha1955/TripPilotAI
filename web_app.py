
from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from agent import ask_trippilot
import uvicorn

app = FastAPI(title="TripPilot AI Voice Assistant")


class ChatRequest(BaseModel):
    message: str


@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>TripPilot AI</title>
        <meta name="viewport" content="width=device-width, initial-scale=1">

        <style>
            body {
                margin: 0;
                font-family: Arial, sans-serif;
                background: #101827;
                color: white;
                text-align: center;
                padding: 40px 15px;
            }

            h1 { color: #67e8f9; }

            .container {
                max-width: 600px;
                margin: 40px auto;
                padding: 25px;
                background: #1e293b;
                border-radius: 20px;
            }

            button {
                padding: 15px 25px;
                margin: 10px;
                border: none;
                border-radius: 30px;
                cursor: pointer;
                font-size: 16px;
            }

            #mic {
                background: #06b6d4;
                color: white;
            }

            #stop {
                background: #ef4444;
                color: white;
            }

            button:disabled {
                opacity: 0.5;
                cursor: not-allowed;
            }

            #status {
                color: #67e8f9;
                min-height: 24px;
            }

            #response {
                margin-top: 25px;
                padding: 15px;
                background: #334155;
                border-radius: 12px;
                min-height: 60px;
                white-space: pre-wrap;
            }

            #transcript {
                color: #cbd5e1;
                margin-top: 15px;
            }
        </style>
    </head>

    <body>

        <h1>✈️ TripPilot AI</h1>
        <p>Your Voice-Based Travel Assistant</p>

        <div class="container">

            <h2>Talk to TripPilot</h2>

            <p id="status">
                Press the microphone and speak.
            </p>

            <button id="mic" onclick="startListening()">
                🎙️ Start Speaking
            </button>

            <button id="stop" onclick="stopListening()">
                Stop
            </button>

            <p id="transcript"></p>

            <div id="response">
                Your AI response will appear here.
            </div>

        </div>

        <script>

            const SpeechRecognition =
                window.SpeechRecognition ||
                window.webkitSpeechRecognition;

            let recognition = null;
            let isListening = false;
            let manuallyStopped = false;
            let hasReceivedSpeech = false;

            const statusBox =
                document.getElementById("status");

            const responseBox =
                document.getElementById("response");

            const transcriptBox =
                document.getElementById("transcript");

            const micButton =
                document.getElementById("mic");


            if (SpeechRecognition) {

                recognition = new SpeechRecognition();

                recognition.lang = "en-US";
                recognition.continuous = false;
                recognition.interimResults = true;
                recognition.maxAlternatives = 1;


                recognition.onstart = function() {

                    isListening = true;
                    manuallyStopped = false;
                    hasReceivedSpeech = false;

                    statusBox.innerText =
                        "Listening... Speak now!";

                    transcriptBox.innerText = "";

                    micButton.disabled = true;

                    console.log("MICROPHONE STARTED");
                };


                recognition.onaudiostart = function() {
                    console.log("AUDIO CAPTURE STARTED");
                };


                recognition.onspeechstart = function() {
                    console.log("SPEECH DETECTED");
                    statusBox.innerText =
                        "I can hear you. Keep speaking...";
                };


                recognition.onspeechend = function() {
                    console.log("SPEECH ENDED");
                };


                recognition.onresult = function(event) {

                    let message = "";

                    for (
                        let i = event.resultIndex;
                        i < event.results.length;
                        i++
                    ) {

                        message +=
                            event.results[i][0].transcript;

                    }

                    transcriptBox.innerText =
                        "You said: " + message;

                    const lastResult =
                        event.results[event.results.length - 1];

                    if (lastResult.isFinal) {

                        hasReceivedSpeech = true;

                        console.log(
                            "FINAL TRANSCRIPT:",
                            message
                        );

                        statusBox.innerText =
                            "Processing your request...";

                        sendMessage(message);
                    }
                };


                recognition.onerror = function(event) {

                    console.error(
                        "MICROPHONE ERROR:",
                        event.error
                    );

                    statusBox.innerText =
                        "Microphone error: " + event.error;

                    isListening = false;
                    micButton.disabled = false;
                };


                recognition.onend = function() {

                    console.log("MICROPHONE STOPPED");

                    isListening = false;
                    micButton.disabled = false;

                    if (manuallyStopped) {
                        statusBox.innerText =
                            "Microphone stopped.";
                    }

                    else if (!hasReceivedSpeech) {
                        statusBox.innerText =
                            "No speech recognized. Please try again and speak clearly.";

                        console.warn(
                            "Recognition ended without a final speech result."
                        );
                    }
                };

            } else {

                statusBox.innerText =
                    "Speech recognition is not supported. Please try Google Chrome.";

                micButton.disabled = true;

                console.error(
                    "SpeechRecognition API is not available."
                );
            }


            function startListening() {

                if (!recognition) {
                    alert(
                        "Speech recognition is not supported in this browser."
                    );
                    return;
                }

                if (isListening) {
                    return;
                }

                try {

                    manuallyStopped = false;
                    recognition.start();

                } catch (error) {

                    console.error(
                        "MICROPHONE START ERROR:",
                        error
                    );

                    statusBox.innerText =
                        "Could not start microphone: " +
                        error.message;
                }
            }


            function stopListening() {

                manuallyStopped = true;

                if (recognition && isListening) {
                    recognition.stop();
                }

                speechSynthesis.cancel();

                statusBox.innerText =
                    "Microphone stopped.";
            }


            async function sendMessage(message) {

                responseBox.innerText =
                    "TripPilot AI is thinking...";

                try {

                    const result = await fetch("/chat", {

                        method: "POST",

                        headers: {
                            "Content-Type": "application/json"
                        },

                        body: JSON.stringify({
                            message: message
                        })

                    });


                    const data = await result.json();

                    if (!result.ok) {
                        throw new Error(
                            data.detail || "Request failed"
                        );
                    }

                    responseBox.innerText = data.answer;

                    const speech =
                        new SpeechSynthesisUtterance(
                            data.answer
                        );

                    speech.lang = "en-IN";
                    speech.rate = 1;

                    speechSynthesis.cancel();
                    speechSynthesis.speak(speech);

                    statusBox.innerText =
                        "Response received. Press microphone to continue.";

                } catch (error) {

                    console.error("CHAT ERROR:", error);

                    responseBox.innerText =
                        "Error: " + error.message;

                    statusBox.innerText =
                        "Something went wrong. Please try again.";
                }
            }

        </script>

    </body>
    </html>
    """


@app.post("/chat")
def chat(request: ChatRequest):

    if not request.message.strip():
        raise HTTPException(
            status_code=400,
            detail="Message cannot be empty."
        )

    try:
        answer = ask_trippilot(request.message)

        return {"answer": answer}

    except Exception as error:

        print("CHAT ERROR:", error)

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )


if __name__ == "__main__":

    uvicorn.run(
        app,
        host="127.0.0.1",
        port=8000
    )
