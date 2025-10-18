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

## Installation

1. Make sure you have Python 3 and Django installed:
```bash
pip install django
```

2. Navigate to the project directory:
```bash
cd code_templates_generator
```

3. Run migrations:
```bash
python3 manage.py migrate
```

4. Start the development server:
```bash
python3 manage.py runserver
```

5. Open your browser and navigate to:
```
http://127.0.0.1:8000/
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

- Python 3.x
- Django 4.2+

## License

This project is open source and available for use in your Android development projects.

## Notes

- The generated code uses modern Android development practices
- Includes View Binding, ViewModel, LiveData, and Coroutines
- All code includes TODO comments for easy customization
- Ready to be integrated into any Android project using Kotlin
