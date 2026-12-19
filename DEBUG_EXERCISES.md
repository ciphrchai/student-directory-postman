# Debugging and Verification

The app now uses the correct behavior by default:

1. PUT requests preserve and update `semester`.
2. The student form sends the `name` field with the correct JSON key.
3. DELETE requests return 404 when the student ID does not exist.
4. GET requests filter by the `branch` query parameter.
5. Duplicate USN values return 409 Conflict.

Run the API collection in Postman after starting the backend, or run the focused
backend tests:

```powershell
python -m unittest discover -s backend -p test_app.py
```
