# python-agents

## Setup

1. Create and activate virtual environment
    `python -m venv ollama-env`
    `source ollama-env/bin/activate`
2. Installing Dependencies
    `pip install ollama`
3. Creating a requirements.txt
    `pip freeze > requirements.txt`
        - To install from this file in the future:
            `pip install -r requirements.txt`

## Agent Example

[user]: HTTP status codes
11:57:26 - LiteLLM:INFO: utils.py:4706 - 
LiteLLM completion() model= llama3.2:1b; provider = ollama_chat
[explainer_agent]: HTTP status codes!

HTTP status codes, also known as HTTP response codes or status indicators, are used to classify the outcome of a request made to a server. They provide a way for the client (usually a web browser) to understand the result of the request, such as whether it was successful or not, and what the status of the request is.

Here's a list of common HTTP status codes:

**Success Codes (200-299)**

* 200 OK: The request was successful. The client received a successful response.
* 201 Created: The request was successful, and a new resource was created.
* 202 Accepted: The request was accepted, and the client is requested to resubmit the request.
* 203 Non-Authoritative Information: The client received non-authoritative information.
* 204 No Content: The client received no content.

**Client Error Codes (400-499)**

* 400 Bad Request: The client's request was invalid or failed.
* 401 Unauthorized: The client is not authorized to access the requested resource.
* 402 Payment Required: The client is required to pay for the requested resource.
* 403 Forbidden: The client is not allowed to access the requested resource.
* 404 Not Found: The client's request was not found.
* 405 Method Not Allowed: The client's request was not allowed by the requested method.
* 406 Not Acceptable: The client's request was not acceptable due to the requested format.
* 407 Proxy Authentication Required: The client must be authenticated before proceeding.
* 408 Request Timeout: The client was unable to wait for a response within the specified time.

**Server Error Codes (500-599)**

* 500 Internal Server Error: The server encountered an internal error.
* 501 Not Implemented: The server does not support the requested feature.
* 502 Bad Gateway: The server received an invalid response from an upstream server.
* 503 Service Unavailable: The server is currently unavailable.
* 504 Gateway Timeout: The server did not receive a response from the upstream server within the specified time.
* 505 HTTP Version Not Supported: The client's browser does not support the requested HTTP version.
* 506 Variant Also Negotiates: The client's browser does not support the requested variant.
* 507 Insufficient Storage: The client's storage is not sufficient to store the requested resource.
* 508 Loop Detected: The client's loop detection mechanism detected a loop.

**Redirect Codes (300-399)**

* 300 Multiple Choices: The client received multiple choices for the requested resource.
* 301 Moved Permanently: The client's requested resource has been permanently moved.
* 302 Found: The client's requested resource has been found.
* 303 See Other: The client's requested resource can be found by using a different URL.
* 304 Not Modified: The client's requested resource has not changed.
* 307 Temporary Redirect: The client's requested resource has been temporarily moved.

**Other Codes**

* 400 Bad Request (also 418 I'm a teapot)
* 401 Unauthorized (also 503 Service Unavailable)
* 404 Not Found (also 503 Service Unavailable)
* 500 Internal Server Error (also 504 Gateway Timeout)

This is not an exhaustive list, but it covers many common HTTP status codes. Remember that the meaning of each code depends on the context in which it is used.
