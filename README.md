# Flask + MySQL Containerized Guestbook Dashboard

A multi-container virtualization project demonstrating a Flask web application communicating with a MySQL database inside an isolated Docker network.

## Application Description
This application is a **Premium Guestbook and Container Dashboard**. It allows users to write public messages that are dynamically persisted to a backend MySQL database. The application showcases container orchestration, volume data persistence, and private bridge networking.

The frontend is a modern glassmorphic dashboard showcasing real-time container metrics such as:
- The dynamic container hostname (verifying container replication/virtualization).
- Real-time database connection status badge.
- Live database server time and query latency.
- CRUD functionality to write, view, and delete messages.

---

## Deployment Requirements
To build and run this application locally, you must install the following software:
- **Docker Desktop** (Version 20.10+ or higher, recommended version with modern Compose support).
- **Git** (to clone/manage the repository).
- **PowerShell** (for Windows systems) or **Bash** (for Linux/macOS systems).

---

## Container List
The application runs on two main containers:

| Container Name | Role | Image | Ports |
| :--- | :--- | :--- | :--- |
| `mysql-container` | Database storage for message persistence | `mysql:8.0` | `3306:3306` (Internal & External) |
| `flask-container` | Web application backend and UI rendering | `flask-web-app` (built locally) | `5000:5000` (External port mapping) |

---

## Network and Volume Details
To facilitate communications and isolate data, Docker uses:
- **Virtual Network (`app-network`)**: A user-defined Docker bridge network. Containers connect to this network to resolve each other by container name (e.g. Flask resolves MySQL via host name `mysql-container`).
- **Named Volume (`mysql-data`)**: A persistent Docker volume mounted to `/var/lib/mysql` in `mysql-container`. This ensures guestbook entries remain intact even if the MySQL container is restarted or deleted.

---

## Container Configuration
The environment configurations are mapped as follows:

### 1. Database Container (`mysql-container`)
- `MYSQL_ROOT_PASSWORD`: Root credentials passcode (`password`).
- `MYSQL_DATABASE`: Default schema initialization (`assignment_db`).
- Volume: `mysql-data` mapped to `/var/lib/mysql`.

### 2. Flask Web Container (`flask-container`)
- `DB_HOST`: Service resolution target (`mysql-container`).
- `DB_USER`: User database authorization role (`root`).
- `DB_PASSWORD`: Password credentials (`password`).
- `DB_NAME`: Database schema namespace (`assignment_db`).

---

## Instructions

### How to Prepare, Run, Pause, and Delete the Application

#### On Windows (PowerShell)
1. **Prepare the Application** (Builds the image, creates networks, and volume):
   ```powershell
   .\prepare-app.ps1
   ```
2. **Run the Application** (Spins up containers):
   ```powershell
   .\start-app.ps1
   ```
3. **Stop (Pause) the Application** (Stops the containers without removing resources):
   ```powershell
   .\stop-app.ps1
   ```
4. **Delete/Remove the Application** (Destroys containers, networks, and volumes):
   ```powershell
   .\remove-app.ps1
   ```

#### On Linux / macOS (Bash)
1. **Prepare the Application**:
   ```bash
   chmod +x *.sh
   ./prepare-app.sh
   ```
2. **Run the Application**:
   ```bash
   ./start-app.sh
   ```
3. **Stop (Pause) the Application**:
   ```bash
   ./stop-app.sh
   ```
4. **Delete/Remove the Application**:
   ```bash
   ./remove-app.sh
   ```

### How to Access the Application
Once the application is running, open your web browser and visit:
[http://localhost:5000](http://localhost:5000)

---

## Example Workflow

### 1. Create application resources
```bash
# For Linux/macOS
./prepare-app.sh
# For Windows PowerShell
.\prepare-app.ps1
```
*Output:*
```text
Preparing app...
[Docker Build Details...]
Preparation complete.
```

### 2. Run the application
```bash
# For Linux/macOS
./start-app.sh
# For Windows PowerShell
.\start-app.ps1
```
*Output:*
```text
Starting application...
Waiting for MySQL to initialize...
Application is running!
Open your browser and visit:
http://localhost:5000
```

### 3. Open a web browser and interact with the application
Go to [http://localhost:5000](http://localhost:5000) to write and view messages!

### 4. Pause the application
```bash
# For Linux/macOS
./stop-app.sh
# For Windows PowerShell
.\stop-app.ps1
```
*Output:*
```text
Stopping app...
Stopped app.
```

### 5. Delete all application resources
```bash
# For Linux/macOS
./remove-app.sh
# For Windows PowerShell
.\remove-app.ps1
```
*Output:*
```text
Removing app...
Removed app.
```
