class TrafficWebSocket {
    constructor() {
        this.ws = null;
        this.listeners = [];
        this.reconnectAttempts = 0;
    }

    connect() {
        this.ws = new WebSocket('ws://localhost:8000/api/v1/traffic/ws');

        this.ws.onopen = () => {
            console.log('WebSocket Connected');
            this.reconnectAttempts = 0;
        };

        this.ws.onmessage = (event) => {
            try {
                const data = JSON.parse(event.data);
                this.listeners.forEach(cb => cb(data));
            } catch (e) {
                console.error("Error parsing WS message", e);
            }
        };

        this.ws.onclose = () => {
            console.log('WebSocket Disconnected');
            this.reconnect();
        };

        this.ws.onerror = (err) => {
            console.error('WebSocket Error', err);
            this.ws.close();
        };
    }

    reconnect() {
        const timeout = Math.min(1000 * (2 ** this.reconnectAttempts), 10000);
        setTimeout(() => {
            this.reconnectAttempts++;
            this.connect();
        }, timeout);
    }

    subscribe(callback) {
        this.listeners.push(callback);
        return () => {
            this.listeners = this.listeners.filter(cb => cb !== callback);
        };
    }
}

export const trafficSocket = new TrafficWebSocket();
