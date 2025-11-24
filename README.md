# TinyTuya Docker Compose Wrapper

A lightweight Docker Compose setup for controlling Tuya-compatible home devices using `tinytuya`. Provides a Flask-based API for local network control via POST requests.

## Requirements

* Tuya device ID and local key, obtained by creating a developer account with Tuya. See the [tinytuya](https://github.com/jasonacox/tinytuya) project for details.
* Static IP assigned to each device, e.g. through your home router.

## Setup

1. Clone this repository.
2. Copy `example.env` to `.env` and configure your devices:

```
SECRET_TOKEN=xxxxx
DEV_ID_PRINTER='xxxx'
DEV_IP_PRINTER='192.168.x.x'
DEV_KEY_PRINTER='xxxxxx'
```

* Each device requires `id`, `key`, and `ip`.
* `SECRET_TOKEN` is used to authenticate POST requests later.

3. Build and start the Docker containers:

```
docker compose build
docker compose up -d
```

## Usage

Default port: 5455
(May be changed in docker-compose.yml)

Example POST request:

```
curl -X POST http://<server_ip>:5455/printer/on -H "X-Auth-Token:<token>"
```

## Adding New Devices

1. Add new values to .env file as described above.

By default, every device supports every action defined in `./scripts`

## Adding New Actions
1. Add a new script for the action, e.g., `./scripts/myaction.py`.
2. Register the new endpoint in `./server.py`:

```python
@app.route("/<device>/myaction", methods=["POST"])
def device_myaction(device):
    token = request.headers.get("X-Auth-Token")
    if token != SECRET:
        abort(401)

    # Call the generalized script with device name
    subprocess.Popen([sys.executable, "/app/scripts/myaction.py", device])
    return "OK\n"
```
