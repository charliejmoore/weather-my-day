# Weather My Day

A scheduled service that checks air quality and weather conditions and pushes a notification when they cross thresholds you care about.

## Development setup

Run these from the project root (`weather-my-day/`). Requires Python 3.9+.

1. **Create a virtual environment:** `python3 -m venv .venv`

2. **Activate it.** You need to do this every time you open a new terminal to work on this project. `source .venv/bin/activate`. To leave the virtual environment later, run `deactivate`.

3. **Install dependencies:** `pip install -r requirements.txt`

4. **Get an AirNow API Key:** Sign up for a free API key on the [AirNow API](https://docs.airnowapi.org/) website.

5. **Create your `.env` file:** use `.env.example` as a template for your `.env`. The `.env` file is already gitignored, but it doesn't hurt to be aware that you do NOT want to commit this. Never stage or commit your `.env`.

## Setting Up ntfy (self-hosting)
[ntfy](https://ntfy.sh/) is an open source HTTP-based pub-sub notification service. You can download their [iphone app](https://apps.apple.com/us/app/ntfy/id1625396347) (or [android here](https://play.google.com/store/apps/details?id=io.heckel.ntfy&pli=1)) to subscribe to your selected topics and get push notifications for them on your phone.

In this project, I made a simple Python server to check weather conditions, analyze them, and publish to a locally-hosted weather alerting ntfy topic that sends a push notification to my phone (assuming I'm on my home network, which is a limitation of this that I am fine with for the purposes of this project, but you should be aware that my exact setup would not work if you were on cellular or away from home).

I hosted my own ntfy instance on my Raspberry Pi using [the Docker setup](https://docs.ntfy.sh/install/#docker) approach.

1. I set up some folders to start with.

`mkdir -p ~/ntfy/cache ~/ntfy/etc`

2. Create `docker-compose.yml` in `~/ntfy` with the following contents:
```yml
services:
  ntfy:
    image: binwiederhier/ntfy
    container_name: ntfy
    command: serve
    volumes:
      - ./cache:/var/cache/ntfy
      - ./etc:/etc/ntfy
    ports:
      - "8080:80" #or whatever you want
    restart: unless-stopped
```

3. Configure ntfy pushing (especially for iOS)
Apple locks down push services unless certain conditions are met. For more info on that, see these [docs](https://docs.ntfy.sh/config/?h=upstream#ios-instant-notifications). To overcome this, add the following file `~/ntfy/etc/server.yml`:

```yml
base-url: "http://<your-raspberry-pi-ip-address>:8080"
upstream-base-url: "https://ntfy.sh"
```

4. Start up the Docker container
- Run `docker compose up -d`

5. Confirm it is running
- Run `docker ps` and you should see ntfy UP

6. Test in browser
On any device on your home network, go to `http://<your-raspberry-pi-ip-address>:8080` and you should see the ntfy web page dashboard.

7. Download and configure the ntfy app on your phone
- Download it
- Open it and go to Settings
- Change the default server to `http://<your-raspberry-pi-ip-address>:8080`
- Subscribe to a topic. You can pick the name. If you were doing this with the public ntfy, you'd need to pick a hard-to-guess name to avoid getting spammed because there's no auth with ntfy, anyone could send you pushes if they had your topic name, but since we are doing this locally-hosted and in-network only, we don't have to worry about that.

8. Test it all out
- Open a terminal on any computer on the network
- Run `curl -d "test message" http://<your-raspberry-pi-ip-address>:8080/your-topic-name`

> If at any point you need to edit the docker-compose.yml or server.yml, you'll need to run `docker compose restart` for the changes to get picked up.

9. Connecting it back to this project
In `.env`, add `http://<your-raspberry-pi-ip-address>:8080/your-topic-name` as your `WEATHER_NTFY_URL` variable so that push notifications are sent per the project criteria.


## How To Run
- Run the project manually by running `python main.py` in the repo.
- Eventually this will evolve to run on a cron job on my Raspberry Pi.

## Still To Come
*Future work on this project includes:*
- Running this all on a cron job on a Raspberry Pi.
- Adding a notification to tell me to take allergy meds if AQI data meets certain criteria.
- Adding a notification to tell me of migraine risk considering AQI and weather data.
- Adding a notification to tell me if I should skip watering my plants or water my plants extra on a given day considering weather data.
