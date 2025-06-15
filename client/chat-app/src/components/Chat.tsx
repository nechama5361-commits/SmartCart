import React, { useState } from 'react';
import axios from 'axios';

const Chat: React.FC = () => {
    const [message, setMessage] = useState('');
    const [reply, setReply] = useState('');
    const [sessionId, setSessionId] = useState('');

    const handleSendMessage = async () => {
        try {
            const response = await axios.post('http://127.0.0.1:8000/chat', {
                message: message
            }, {
                headers: {
                    'Content-Type': 'application/json',
                    'session-id': sessionId
                }
            }
            );
            setReply(response.data.reply);
            setMessage('');
        } catch (error) {
            console.error('Error sending message:', error);
        }
    };

    return (
        <div>
            <h1>Chat</h1>
            <div>
                <input
                    type="text"
                    value={sessionId}
                    onChange={(e) => setSessionId(e.target.value)}
                    placeholder="Enter your session ID"
                />
            </div>
            <div>
                <textarea
                    value={message}
                    onChange={(e) => setMessage(e.target.value)}
                    placeholder="Type your message here..."
                />
            </div>
            <button onClick={handleSendMessage}>Send</button>
            {reply && <div><strong>Reply:</strong> {reply}</div>}
        </div>
    );
};

export default Chat;
