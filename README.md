# Android Code Generator

A Django web application that generates Android Fragment and ViewModel boilerplate code based on class names. This tool helps Android developers save time by automatically creating well-structured code with helpful functions.

## Features

- **Web-based Interface**: Beautiful, responsive UI for generating code
- **Customizable Base Classes**: Choose from multiple parent classes:
  - **Fragment Options**: Fragment (default), BaseFragment, PaymentFragment, BottomSheetDialogFragment
  - **ViewModel Options**: ViewModel (default), BaseViewModel, PaymentViewModel, RepositoryViewModel
- **Fragment Generation**: Creates Android Fragment with:
  - View Binding setup
  - ViewModel integration
  - Lifecycle methods
  - Observer setup for LiveData
  - Helper functions (setupUI, showLoading, showError, navigation)

- **ViewModel Generation**: Creates Android ViewModel with:
  - LiveData state management
  - Loading and error states
  - Coroutine support
  - Common CRUD operations (load, save, delete)
  - Search/filter functionality
  - Error handling

## Generated Code Includes

### Fragment Features
- Proper view binding with null safety
- ViewModel integration using `by viewModels()`
- Lifecycle-aware observers
- UI setup and event listeners
- Loading indicators
- Error handling
- Navigation helper

### ViewModel Features
- UI State data class
- Loading state management
- Error message handling
- Data loading with coroutines
- Item selection handling
- Save and delete operations
- Search/filter functionality
- Error handling and logging

## Installation & Setup

You can run this project either with Docker (recommended) or without Docker.

### Option 1: Running with Docker (Recommended)

Docker provides an isolated environment and ensures the application runs consistently across different systems.

#### Prerequisites
- Docker installed on your system ([Install Docker](https://docs.docker.com/get-docker/))
- Docker Compose installed ([Install Docker Compose](https://docs.docker.com/compose/install/))

#### Steps

1. **Clone or navigate to the project directory:**
```bash
cd code_templates_generator
```

2. **Build and start the application:**
```bash
docker-compose up --build
```

3. **Access the application:**
Open your browser and navigate to:
```
http://localhost:8000/
```

4. **Stop the application:**
Press `Ctrl + C` in the terminal, or run:
```bash
docker-compose down
```

#### Useful Docker Commands

```bash
# Start the application (without rebuilding)
docker-compose up

# Start in detached mode (runs in background)
docker-compose up -d

# View logs
docker-compose logs -f

# Stop the application
docker-compose down

# Restart the application
docker-compose restart

# Run Django commands inside the container
docker-compose exec web python manage.py migrate
docker-compose exec web python manage.py createsuperuser
```

---

### Option 2: Running without Docker

If you prefer to run the application directly on your system without Docker.

#### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

#### Steps

1. **Navigate to the project directory:**
```bash
cd code_templates_generator
```

2. **Create a virtual environment (recommended):**
```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate

# On Windows:
venv\Scripts\activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

4. **Run database migrations:**
```bash
python3 manage.py migrate
```

5. **Collect static files:**
```bash
python3 manage.py collectstatic --noinput
```

6. **Start the development server:**
```bash
python3 manage.py runserver
```

7. **Access the application:**
Open your browser and navigate to:
```
http://127.0.0.1:8000/
```

8. **Stop the server:**
Press `Ctrl + C` in the terminal

#### Deactivate Virtual Environment
```bash
deactivate
```

## Usage

1. Enter a class name in the input field (e.g., "User", "Product", "Profile")
2. Select the base class for your Fragment (default: Fragment)
3. Select the base class for your ViewModel (default: ViewModel)
4. Click "Generate Code"
5. View the generated Fragment and ViewModel code
6. Click "Copy" buttons to copy the code to your clipboard
7. Paste the code into your Android project

## Example

Input: `User`

Generates:
- `UserFragment.kt` - A complete Fragment with all necessary setup
- `UserViewModel.kt` - A ViewModel with state management and common operations

## Project Structure

```
code_templates_generator/
├── code_generator/          # Django project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── generator/               # Main application
│   ├── views.py            # Code generation logic
│   ├── urls.py             # URL routing
│   └── templates/
│       └── generator/
│           └── index.html  # Frontend interface
├── Dockerfile              # Docker image configuration
├── docker-compose.yml      # Docker Compose configuration
├── .dockerignore           # Docker build exclusions
├── .gitignore              # Git exclusions
├── requirements.txt        # Python dependencies
├── manage.py
└── README.md
```

## API Endpoint

### POST /api/generate/

Generates Fragment and ViewModel code based on class name.

**Request Body:**
```json
{
  "class_name": "User",
  "fragment_base": "BaseFragment",
  "viewmodel_base": "PaymentViewModel"
}
```

**Response:**
```json
{
  "fragment": "...",
  "viewmodel": "...",
  "fragment_filename": "UserFragment.kt",
  "viewmodel_filename": "UserViewModel.kt"
}
```

## Customization

You can customize the generated code templates by editing the functions in `generator/views.py`:

- `generate_fragment()` - Modify Fragment template
- `generate_viewmodel()` - Modify ViewModel template

## Requirements

### For Docker Setup
- Docker 20.10+
- Docker Compose 2.0+

### For Local Setup (without Docker)
- Python 3.8+
- Django 4.2+
- pip (Python package manager)

All Python dependencies are listed in `requirements.txt`

## License

This project is open source and available for use in your Android development projects.

## Notes

- The generated code uses modern Android development practices
- Includes View Binding, ViewModel, LiveData, and Coroutines
- All code includes TODO comments for easy customization
- Ready to be integrated into any Android project using Kotlin
