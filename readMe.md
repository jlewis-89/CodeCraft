
## 1. Project Overview and Description
Welcome to **CodeCraftHub**! This project is a backend application that provides a **REST API** (Representational State Transfer Application Programming Interface) to manage a catalog of coding courses. 

If you are learning about APIs for the first time, think of an API as a "waiter" in a restaurant. You (the user) give the waiter your order (a request), and the waiter brings that order to the kitchen (the backend server) and returns with your food (the data response). 

CodeCraftHub allows you to perform basic operations on coding courses, such as creating new ones, listing them out, updating their details, and deleting them. Instead of a complex database, it stores all information locally in a simple text file (`courses.json`).

---

## 2. Features List
- **Create, Read, Update, Delete (CRUD)**: Fully functional endpoints for managing course data.
- **JSON File Storage**: Automatically saves all your data to a `courses.json` file, so no database installation is required.
- **Data Validation**: Ensures that incoming data contains the required fields and uses valid statuses (e.g., "Not Started", "In Progress", "Completed").
- **Auto-incrementing IDs**: Automatically assigns unique ID numbers to every newly created course.
- **Error Handling**: Returns beginner-friendly error messages and proper HTTP status codes (like 404 for "Not Found" or 400 for "Bad Request").

---

## 3. Installation Instructions (Step-by-Step)
Follow these steps to set up the project on your own machine.

**Prerequisite**: You must have Python 3.7+ installed on your computer.

1. **Open your Terminal (or Command Prompt).**
2. **Navigate to the project folder**:
   ```bash
   cd path/to/CodeCraftHub/backup
   ```
   *(Note: Ensure you are in the directory where `app.py` is located).*
3. **Create a Virtual Environment** (Highly Recommended):
   This creates a safe, isolated "bubble" for your project so dependencies don't interfere with your computer.
   ```bash
   python -m venv venv
   ```
4. **Activate the Virtual Environment**:
   - **Windows:**
     ```bash
     venv\Scripts\activate
     ```
   - **Mac/Linux:**
     ```bash
     source venv/bin/activate
     ```
5. **Install Flask**:
   Flask is the Python tool we use to build our API.
   ```bash
   pip install Flask
   ```

---

## 4. How to Run the Application
With your virtual environment active and Flask installed, you are ready to start the server!

1. In your terminal, run the following command:
   ```bash
   python app.py
   ```
2. You should see a message confirming the server has started:
   ```
   CodeCraftHub API is starting...
   Data will be stored in: ...\courses.json
   API will be available at: http://localhost:5000
   ```
3. Leave this terminal window open. Your API is now actively listening for requests!

---

## 5. API Endpoints Documentation
Below is a list of the actions you can take using this API. 
*Note: You can test these endpoints using tools like Postman, Thunder Client, or by typing `curl` commands in a new terminal window.*

### **1. Get All Courses**
- **Method:** `GET`
- **URL:** `http://localhost:5000/api/courses`
- **Description:** Returns a list of all courses currently in the system.
- **Example Request (cURL):**
  ```bash
  curl -X GET http://localhost:5000/api/courses
  ```

### **2. Get a Specific Course**
- **Method:** `GET`
- **URL:** `http://localhost:5000/api/courses/<course_id>`
- **Description:** Retrieves the details of a single course by its ID.
- **Example Request (cURL):**
  ```bash
  curl -X GET http://localhost:5000/api/courses/1
  ```

### **3. Add a New Course**
- **Method:** `POST`
- **URL:** `http://localhost:5000/api/courses`
- **Description:** Creates a new course. You must provide a JSON body with a `name`, `description`, `target_date`, and a `status` (must be: *Not Started*, *In Progress*, or *Completed*).
- **Example Request (cURL):**
  ```bash
  curl -X POST http://localhost:5000/api/courses \
  -H "Content-Type: application/json" \
  -d "{\"name\":\"Python Basics\", \"description\":\"Learn Python\", \"target_date\":\"2026-12-31\", \"status\":\"Not Started\"}"
  ```

### **4. Update a Course**
- **Method:** `PUT`
- **URL:** `http://localhost:5000/api/courses/<course_id>`
- **Description:** Updates the fields of an existing course.
- **Example Request (cURL):**
  ```bash
  curl -X PUT http://localhost:5000/api/courses/1 \
  -H "Content-Type: application/json" \
  -d "{\"status\":\"In Progress\"}"
  ```

### **5. Delete a Course**
- **Method:** `DELETE`
- **URL:** `http://localhost:5000/api/courses/<course_id>`
- **Description:** Deletes the course permanently from the system.
- **Example Request (cURL):**
  ```bash
  curl -X DELETE http://localhost:5000/api/courses/1
  ```

---

## 6. Testing Instructions
Automated testing ensures your API works correctly without having to test it manually every time you change the code. A test suite is provided in `test_app.py`.

1. Stop the running server by pressing `Ctrl + C` in your terminal.
2. Make sure you are in the directory containing `test_app.py`.
3. Run the tests using Python's built-in `unittest` module:
   ```bash
   python -m unittest test_app.py
   ```
4. You should see an output that looks like `......` followed by `OK`, meaning all tests passed successfully!

---

## 7. Troubleshooting Common Issues

**Issue:** `ModuleNotFoundError: No module named 'flask'`
- **Solution:** This means Flask isn't installed in your current environment. Make sure you have activated your virtual environment (Step 4 of Installation) and ran `pip install Flask`.

**Issue:** `OSError: [Errno 98] Address already in use` (or Port 5000 is occupied)
- **Solution:** Another application (or an older run of this API) is already using port 5000. Find the other terminal window running the app and close it, or change the port in `app.py` from `5000` to `5001`.

**Issue:** API returns `{"success": false, "error": "Missing required field..."}` when sending a POST request.
- **Solution:** When creating a course, you *must* send all four fields: `name`, `description`, `target_date`, and `status`. Double-check your JSON data payload for spelling mistakes.

**Issue:** `json.decoder.JSONDecodeError`
- **Solution:** Your `courses.json` file may have gotten corrupted (e.g., invalid JSON syntax). Simply delete the `courses.json` file. The app will automatically generate a fresh, empty one on its next run.

---

## 8. Project Structure Explanation
Here is what each file in the project does:

```text
CodeCraftHub/
│
├── backup/                   # Code folder containing active project files
│   ├── app.py                # The main application file. Contains the server setup and all of our API route definitions (GET, POST, etc.)
│   ├── courses.json          # Our "Database". The application automatically creates and edits this file to save your data permanently.
│   └── test_app.py           # The automated testing file. Runs simulated API calls to ensure `app.py` behaves exactly as expected.
│
└── README.md                 # The documentation file you are reading right now!
```