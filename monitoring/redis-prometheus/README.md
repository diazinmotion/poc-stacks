# Redis Monitoring Stack

A complete Docker Compose stack for monitoring Redis performance and testing it under heavy load.

## 📦 Stack Components

- **Redis:** The target caching server. (Note: Mapped to port `6380` on the host to avoid local conflicts).
- **Redis Exporter:** Connects to Redis, extracts internal metrics, and exposes them in a Prometheus-friendly format.
- **Prometheus:** A time-series database that continuously scrapes and stores the metrics from the exporter (Access on port `9090`).
- **Grafana:** The visualization interface to build interactive dashboards (Access on port `3000`).

---

## 🚀 Setup and Running

1. Ensure you have **Docker** and **Docker Compose** installed.
2. Open your terminal in this directory (`/Users/itpelnidev/Desktop/redis-prom`).
3. Start the stack in the background by running:
   ```bash
   docker compose up -d
   ```
4. Verify that all 4 containers are running smoothly:
   ```bash
   docker compose ps
   ```

---

## 📊 Configuring Grafana

### 1. Login to Grafana
- Open your web browser and navigate to: [http://localhost:3000](http://localhost:3000)
- **Username:** `admin`
- **Password:** `admin`
- *(Grafana will prompt you to change the password upon your first login. You can change it or skip.)*

### 2. Add Prometheus as a Data Source
To visualize data, Grafana needs to know where to pull it from.
1. On the left sidebar menu, go to **Connections** > **Data sources**.
2. Click **Add data source** and select **Prometheus**.
3. In the **Connection** section under **Prometheus server URL**, enter the internal Docker container name: 
   ```text
   http://prometheus:9090
   ```
4. Scroll to the bottom and click **Save & test**. You should see a green success message saying "Successfully queried the Prometheus API."

### 3. Import the Redis Dashboard
Instead of building a dashboard from scratch, you can import an excellent, pre-configured community dashboard.
1. On the left sidebar menu, click the **Dashboards** icon, then click **New** > **Import**.
2. Under the "Find and import dashboards" section, enter the ID: **`763`** (or try `11835` for an alternative).
3. Click the **Load** button.
4. At the bottom of the page, locate the **Prometheus** dropdown and select the Prometheus data source you just created.
5. Click **Import**. You will immediately be taken to a fully populated dashboard showing your Redis metrics!

### 4. Adding Custom Panels (e.g., Active Clients)
If you want to track a specific metric like "Max Clients" or "Connected Clients":
1. Open your dashboard and click the **Add panel** button at the top right, then select **Add new panel**.
2. Under the **Query** tab at the bottom, enter one of the following PromQL queries into the "Metrics browser" field:
   - To view the current number of active connections: `redis_connected_clients`
   - To view the server's configured maximum client limit: `redis_config_maxclients`
3. On the right-hand panel, change the **Title** to "Active Clients".
4. Choose your preferred visualization type (e.g., **Stat** or **Time series**).
5. Click **Apply** in the top right to save the panel to your dashboard.

---

## 🔥 Generating Load (Stress Test)

To see the monitoring stack in action, use the included Python script (`stress_test.py`) to simulate heavy traffic against the Redis server.

### Prerequisites
1. Open your terminal in this directory.
2. Set up a Python virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```
3. Install the Redis library:
   ```bash
   pip install redis
   ```

### Running the Test
Execute the script to start the load generation:
```bash
python stress_test.py
```
*Tip: As soon as the script starts, open your Grafana dashboard. You will see a massive spike in Network I/O, Commands/Sec, and Connected Clients!*
