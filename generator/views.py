from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json

def get_fragment_imports(base_class):
    """Get appropriate imports based on Fragment base class"""
    if base_class == 'Fragment':
        return 'import androidx.fragment.app.Fragment'
    elif base_class == 'BaseFragment':
        return 'import com.example.app.base.BaseFragment'
    elif base_class == 'PaymentFragment':
        return 'import com.example.app.payment.PaymentFragment'
    elif base_class == 'BottomSheetDialogFragment':
        return 'import com.google.android.material.bottomsheet.BottomSheetDialogFragment'
    else:
        return 'import androidx.fragment.app.Fragment'

def get_viewmodel_imports(base_class):
    """Get appropriate imports based on ViewModel base class"""
    if base_class == 'ViewModel':
        return 'import androidx.lifecycle.ViewModel'
    elif base_class == 'BaseViewModel':
        return 'import com.example.app.base.BaseViewModel'
    elif base_class == 'PaymentViewModel':
        return 'import com.example.app.payment.PaymentViewModel'
    elif base_class == 'RepositoryViewModel':
        return 'import com.example.app.repository.RepositoryViewModel'
    else:
        return 'import androidx.lifecycle.ViewModel'

def index(request):
    """Render the main page"""
    return render(request, 'generator/index.html')

@csrf_exempt
def generate_code(request):
    """Generate Android Fragment and ViewModel code"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            class_name = data.get('class_name', '')
            fragment_base = data.get('fragment_base', 'Fragment')
            viewmodel_base = data.get('viewmodel_base', 'ViewModel')

            if not class_name:
                return JsonResponse({'error': 'Class name is required'}, status=400)

            # Generate Fragment code
            fragment_code = generate_fragment(class_name, fragment_base)

            # Generate ViewModel code
            viewmodel_code = generate_viewmodel(class_name, viewmodel_base)

            return JsonResponse({
                'fragment': fragment_code,
                'viewmodel': viewmodel_code,
                'fragment_filename': f"{class_name}Fragment.kt",
                'viewmodel_filename': f"{class_name}ViewModel.kt"
            })
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)

    return JsonResponse({'error': 'Only POST method is allowed'}, status=405)

def generate_fragment(class_name, base_class='Fragment'):
    """Generate Android Fragment code with helpful functions"""
    # Determine imports based on base class
    imports = get_fragment_imports(base_class)

    return f'''package com.example.app.ui.{class_name.lower()}

import android.os.Bundle
import android.view.LayoutInflater
import android.view.View
import android.view.ViewGroup
{imports}
import androidx.fragment.app.viewModels
import androidx.lifecycle.Observer
import com.example.app.databinding.Fragment{class_name}Binding

class {class_name}Fragment : {base_class}() {{

    private var _binding: Fragment{class_name}Binding? = null
    private val binding get() = _binding!!

    private val viewModel: {class_name}ViewModel by viewModels()

    override fun onCreateView(
        inflater: LayoutInflater,
        container: ViewGroup?,
        savedInstanceState: Bundle?
    ): View {{
        _binding = Fragment{class_name}Binding.inflate(inflater, container, false)
        return binding.root
    }}

    override fun onViewCreated(view: View, savedInstanceState: Bundle?) {{
        super.onViewCreated(view, savedInstanceState)
        setupUI()
        setupObservers()
        setupListeners()
    }}

    /**
     * Initialize UI components
     */
    private fun setupUI() {{
        // TODO: Initialize UI components
    }}

    /**
     * Setup observers for LiveData/StateFlow from ViewModel
     */
    private fun setupObservers() {{
        viewModel.uiState.observe(viewLifecycleOwner) {{ state ->
            // TODO: Update UI based on state
            updateUI(state)
        }}

        viewModel.isLoading.observe(viewLifecycleOwner) {{ isLoading ->
            showLoading(isLoading)
        }}

        viewModel.errorMessage.observe(viewLifecycleOwner) {{ error ->
            error?.let {{ showError(it) }}
        }}
    }}

    /**
     * Setup click listeners and other event handlers
     */
    private fun setupListeners() {{
        // TODO: Setup listeners
        binding.apply {{
            // Example: button.setOnClickListener {{ viewModel.onButtonClick() }}
        }}
    }}

    /**
     * Update UI based on state
     */
    private fun updateUI(state: {class_name}UiState) {{
        // TODO: Update UI components based on state
    }}

    /**
     * Show/hide loading indicator
     */
    private fun showLoading(isLoading: Boolean) {{
        binding.apply {{
            // TODO: Show/hide progress bar
            // progressBar.visibility = if (isLoading) View.VISIBLE else View.GONE
        }}
    }}

    /**
     * Display error message
     */
    private fun showError(message: String) {{
        // TODO: Show error message (e.g., Toast, Snackbar)
        // Toast.makeText(requireContext(), message, Toast.LENGTH_SHORT).show()
    }}

    /**
     * Navigate to another screen
     */
    private fun navigateTo(destination: Int) {{
        // TODO: Implement navigation
        // findNavController().navigate(destination)
    }}

    override fun onDestroyView() {{
        super.onDestroyView()
        _binding = null
    }}
}}'''

def generate_viewmodel(class_name, base_class='ViewModel'):
    """Generate Android ViewModel code with helpful functions"""
    # Determine imports based on base class
    imports = get_viewmodel_imports(base_class)

    return f'''package com.example.app.ui.{class_name.lower()}

import androidx.lifecycle.LiveData
import androidx.lifecycle.MutableLiveData
{imports}
import androidx.lifecycle.viewModelScope
import kotlinx.coroutines.launch

/**
 * UI State for {class_name}Fragment
 */
data class {class_name}UiState(
    val data: List<Any> = emptyList(),
    val selectedItem: Any? = null
)

class {class_name}ViewModel : {base_class}() {{

    private val _uiState = MutableLiveData<{class_name}UiState>()
    val uiState: LiveData<{class_name}UiState> = _uiState

    private val _isLoading = MutableLiveData<Boolean>()
    val isLoading: LiveData<Boolean> = _isLoading

    private val _errorMessage = MutableLiveData<String?>()
    val errorMessage: LiveData<String?> = _errorMessage

    init {{
        // Initialize with default state
        _uiState.value = {class_name}UiState()
        loadData()
    }}

    /**
     * Load data from repository or use case
     */
    fun loadData() {{
        viewModelScope.launch {{
            try {{
                _isLoading.value = true
                _errorMessage.value = null

                // TODO: Implement data loading logic
                // val result = repository.getData()
                // _uiState.value = _uiState.value?.copy(data = result)

            }} catch (e: Exception) {{
                handleError(e)
            }} finally {{
                _isLoading.value = false
            }}
        }}
    }}

    /**
     * Refresh data
     */
    fun refresh() {{
        loadData()
    }}

    /**
     * Handle item selection
     */
    fun onItemSelected(item: Any) {{
        _uiState.value = _uiState.value?.copy(selectedItem = item)
    }}

    /**
     * Handle button click events
     */
    fun onButtonClick() {{
        viewModelScope.launch {{
            try {{
                _isLoading.value = true
                // TODO: Implement button click logic
            }} catch (e: Exception) {{
                handleError(e)
            }} finally {{
                _isLoading.value = false
            }}
        }}
    }}

    /**
     * Save data
     */
    fun saveData(data: Any) {{
        viewModelScope.launch {{
            try {{
                _isLoading.value = true
                _errorMessage.value = null

                // TODO: Implement save logic
                // repository.save(data)

            }} catch (e: Exception) {{
                handleError(e)
            }} finally {{
                _isLoading.value = false
            }}
        }}
    }}

    /**
     * Delete data
     */
    fun deleteData(id: String) {{
        viewModelScope.launch {{
            try {{
                _isLoading.value = true
                _errorMessage.value = null

                // TODO: Implement delete logic
                // repository.delete(id)

            }} catch (e: Exception) {{
                handleError(e)
            }} finally {{
                _isLoading.value = false
            }}
        }}
    }}

    /**
     * Search/Filter data
     */
    fun searchData(query: String) {{
        viewModelScope.launch {{
            try {{
                _isLoading.value = true

                // TODO: Implement search logic
                // val filteredData = repository.search(query)
                // _uiState.value = _uiState.value?.copy(data = filteredData)

            }} catch (e: Exception) {{
                handleError(e)
            }} finally {{
                _isLoading.value = false
            }}
        }}
    }}

    /**
     * Handle errors
     */
    private fun handleError(error: Exception) {{
        _errorMessage.value = error.message ?: "An unknown error occurred"
        // TODO: Log error for debugging
        // Log.e(TAG, "Error: ${{error.message}}", error)
    }}

    /**
     * Clear error message
     */
    fun clearError() {{
        _errorMessage.value = null
    }}

    /**
     * Reset to initial state
     */
    fun reset() {{
        _uiState.value = {class_name}UiState()
        _errorMessage.value = null
    }}

    companion object {{
        private const val TAG = "{class_name}ViewModel"
    }}
}}'''
