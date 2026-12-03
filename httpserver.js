/*
 * CS331 Project 5 - HTTP Server
 * Author: Parth Thapa Chhetri
 */

const http = require("http");

const PORT = Number(process.argv[2] || 15003);
const HOST = "0.0.0.0";

const RESPONSE = "Hello from the CS331 server!!!";

const server = http.createServer((req, res) => {

    if (req.method === "GET" && req.url === "/") {

        res.writeHead(200, {
            "Content-Type": "text/plain",
            "Content-Length": Buffer.byteLength(RESPONSE),
            "Connection": "close"
        });

        res.end(RESPONSE);

    } else {
        res.writeHead(404);
        res.end("Not Found");
    }
});

server.listen(PORT, HOST, () => {
    console.log(`HTTP server listening on port ${PORT}`);
});