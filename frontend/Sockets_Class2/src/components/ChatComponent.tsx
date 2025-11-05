import type React from 'react';
import { useState} from 'react';
import { useRef } from 'react';

interface MessageData{
    message: string;
    username: string;
    timestamp: string;
}

export const ChatComponent: React.FC = () => {
    const [socket, setSocket] = useState<any>(null);
    const [isConnected, setIsConnected] = useState<boolean>(false);
    const [messages, setMessages] = useState<MessageData[]>([]);
    const [username, setUsername] = useState<string>('');
    const [inputValue, setInputValue] = useState<string>('');
    const toast = useRef<any>(null);

    return (
        <div>
            <h1>Hola,Chatea sin limites</h1>
        </div>
    );
}