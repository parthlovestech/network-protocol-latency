/*
 * CS331 Project 5 - HTTPS Server
 * Author: Parth Thapa Chhetri
 */

const https = require("https");
const fs = require("fs");
const path = require("path");

const PORT = Number(process.argv[2] || 15004);
const HOST = "0.0.0.0";

const RESPONSE = "Hello from the CS331 server!!!";

const options = {
    key: fs.readFileSync(
        path.join(__dirname, "certs", "key.pem")
    ),

    cert: fs.readFileSync(
        path.join(__dirname, "certs", "cert.pem")
    ),

    minVersion: "TLSv1.2"
};

const server = https.createServer(options, (req, res) => {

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
    console.log(`HTTPS server listening on port ${PORT}`);
});