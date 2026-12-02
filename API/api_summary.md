# API Summary

## What is a REST API?

A REST API allows different software applications to communicate with each other over the internet using HTTP requests. It allows a client to request data or perform actions on a server. The server sends a response, often in JSON format.

## HTTP Status Codes

- **200 OK:** The request was successful and the server returned the requested data.
- **404 Not Found:** The requested resource could not be found on the server.

## jq Filter

The filter used was:

`jq '{name:.name, repos:.public_repos, followers:.followers, joined:.created_at}'`

- `name:.name` extracts the name field.
- `repos:.public_repos` extracts the public repository count.
- `followers:.followers` extracts the follower count.
- `joined:.created_at` extracts the account creation date.

## JSONPlaceholder

The posts data was downloaded from JSONPlaceholder.

The command `jq length` counts the number of items in the JSON array.
