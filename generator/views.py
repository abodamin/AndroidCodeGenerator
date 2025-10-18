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

def get_activity_imports(base_class):
    """Get appropriate imports based on Activity base class"""
    if base_class == 'AppCompatActivity':
        return 'import androidx.appcompat.app.AppCompatActivity'
    elif base_class == 'BaseActivity':
        return 'import com.example.app.base.BaseActivity'
    elif base_class == 'SuccessActivity':
        return 'import com.example.app.success.SuccessActivity'
    elif base_class == 'HostActivity':
        return 'import com.example.app.host.HostActivity'
    elif base_class == 'MainActivity':
        return 'import com.example.app.main.MainActivity'
    else:
        return 'import androidx.appcompat.app.AppCompatActivity'

def index(request):
    """Render the main page"""
    return render(request, 'generator/index.html')

@csrf_exempt
def generate_code(request):
    """Generate Android or iOS code based on platform selection"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            class_name = data.get('class_name', '')
            platform = data.get('platform', 'android')  # 'android' or 'ios'
            component_type = data.get('component_type', 'fragment')  # 'fragment' or 'activity'
            fragment_base = data.get('fragment_base', 'Fragment')
            activity_base = data.get('activity_base', 'AppCompatActivity')
            viewmodel_base = data.get('viewmodel_base', 'ViewModel')

            if not class_name:
                return JsonResponse({'error': 'Class name is required'}, status=400)

            if platform == 'ios':
                # Generate iOS code
                view_code = generate_ios_view(class_name)
                viewmodel_code = generate_ios_viewmodel(class_name)

                return JsonResponse({
                    'fragment': view_code,
                    'viewmodel': viewmodel_code,
                    'fragment_filename': f"{class_name}View.swift",
                    'viewmodel_filename': f"{class_name}ViewModel.swift"
                })
            else:
                # Generate Android code
                if component_type == 'activity':
                    # Generate Activity
                    activity_code = generate_activity(class_name, activity_base)
                    viewmodel_code = generate_viewmodel(class_name, viewmodel_base)

                    return JsonResponse({
                        'fragment': activity_code,
                        'viewmodel': viewmodel_code,
                        'fragment_filename': f"{class_name}Activity.kt",
                        'viewmodel_filename': f"{class_name}ViewModel.kt"
                    })
                else:
                    # Generate Fragment
                    fragment_code = generate_fragment(class_name, fragment_base)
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

def generate_activity(class_name, base_class='AppCompatActivity'):
    """Generate Android Activity code with helpful functions"""
    # Determine imports based on base class
    imports = get_activity_imports(base_class)

    return f'''package com.example.app.ui.{class_name.lower()}

import android.os.Bundle
import android.view.View
{imports}
import androidx.activity.viewModels
import androidx.lifecycle.Observer
import com.example.app.databinding.Activity{class_name}Binding

class {class_name}Activity : {base_class}() {{

    private lateinit var binding: Activity{class_name}Binding
    private val viewModel: {class_name}ViewModel by viewModels()

    override fun onCreate(savedInstanceState: Bundle?) {{
        super.onCreate(savedInstanceState)

        // Initialize View Binding
        binding = Activity{class_name}Binding.inflate(layoutInflater)
        setContentView(binding.root)

        setupUI()
        setupObservers()
        setupListeners()

        // Load initial data
        viewModel.loadData()
    }}

    /**
     * Initialize UI components and toolbar
     */
    private fun setupUI() {{
        // Setup toolbar if needed
        setSupportActionBar(binding.toolbar)
        supportActionBar?.apply {{
            setDisplayHomeAsUpEnabled(true)
            title = "{class_name}"
        }}

        // TODO: Initialize other UI components
    }}

    /**
     * Setup observers for LiveData/StateFlow from ViewModel
     */
    private fun setupObservers() {{
        viewModel.uiState.observe(this) {{ state ->
            // TODO: Update UI based on state
            updateUI(state)
        }}

        viewModel.isLoading.observe(this) {{ isLoading ->
            showLoading(isLoading)
        }}

        viewModel.errorMessage.observe(this) {{ error ->
            error?.let {{ showError(it) }}
        }}
    }}

    /**
     * Setup click listeners and other event handlers
     */
    private fun setupListeners() {{
        binding.apply {{
            // TODO: Setup listeners
            // Example: btnSubmit.setOnClickListener {{ viewModel.onSubmit() }}
            // Example: fabAdd.setOnClickListener {{ showAddDialog() }}
        }}
    }}

    /**
     * Update UI based on state
     */
    private fun updateUI(state: {class_name}UiState) {{
        binding.apply {{
            // TODO: Update UI components based on state
            // Example: tvTitle.text = state.title
            // Example: recyclerView.adapter?.notifyDataSetChanged()
        }}
    }}

    /**
     * Show/hide loading indicator
     */
    private fun showLoading(isLoading: Boolean) {{
        binding.apply {{
            progressBar.visibility = if (isLoading) View.VISIBLE else View.GONE
            // Optionally disable UI during loading
            // contentLayout.isEnabled = !isLoading
        }}
    }}

    /**
     * Display error message
     */
    private fun showError(message: String) {{
        // TODO: Show error message (e.g., Snackbar, AlertDialog)
        // Snackbar.make(binding.root, message, Snackbar.LENGTH_LONG).show()
    }}

    /**
     * Navigate to another activity
     */
    private fun navigateToActivity(activityClass: Class<*>) {{
        // TODO: Implement navigation
        // startActivity(Intent(this, activityClass))
    }}

    /**
     * Show a dialog
     */
    private fun showDialog(title: String, message: String) {{
        // TODO: Implement dialog
        // AlertDialog.Builder(this)
        //     .setTitle(title)
        //     .setMessage(message)
        //     .setPositiveButton("OK") {{ dialog, _ -> dialog.dismiss() }}
        //     .show()
    }}

    /**
     * Handle back button press
     */
    override fun onSupportNavigateUp(): Boolean {{
        onBackPressed()
        return true
    }}

    /**
     * Handle options menu item selection
     */
    override fun onOptionsItemSelected(item: android.view.MenuItem): Boolean {{
        return when (item.itemId) {{
            android.R.id.home -> {{
                onBackPressed()
                true
            }}
            else -> super.onOptionsItemSelected(item)
        }}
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

def generate_ios_view(class_name):
    """Generate iOS SwiftUI View code with helpful functions"""
    return f'''import SwiftUI

struct {class_name}View: View {{

    // ViewModel to manage state and business logic
    @StateObject private var viewModel = {class_name}ViewModel()

    // MARK: - Body

    var body: some View {{
        NavigationView {{
            ZStack {{
                // Main content
                contentView

                // Loading overlay
                if viewModel.isLoading {{
                    loadingView
                }}
            }}
            .navigationTitle("{class_name}")
            .navigationBarTitleDisplayMode(.large)
            .toolbar {{
                ToolbarItem(placement: .navigationBarTrailing) {{
                    refreshButton
                }}
            }}
            .alert("Error", isPresented: $viewModel.showError) {{
                Alert(
                    title: Text("Error"),
                    message: Text(viewModel.errorMessage),
                    dismissButton: .default(Text("OK")) {{
                        viewModel.clearError()
                    }}
                )
            }}
        }}
        .onAppear {{
            viewModel.loadData()
        }}
    }}

    // MARK: - Content View

    private var contentView: some View {{
        VStack(spacing: 20) {{
            // TODO: Add your main content here

            if viewModel.items.isEmpty && !viewModel.isLoading {{
                emptyStateView
            }} else {{
                listView
            }}
        }}
        .padding()
    }}

    // MARK: - List View

    private var listView: some View {{
        List {{
            ForEach(viewModel.items) {{ item in
                itemRow(item)
                    .onTapGesture {{
                        viewModel.selectItem(item)
                    }}
            }}
            .onDelete {{ indexSet in
                viewModel.deleteItems(at: indexSet)
            }}
        }}
        .listStyle(InsetGroupedListStyle())
    }}

    // MARK: - Item Row

    private func itemRow(_ item: {class_name}Item) -> some View {{
        HStack {{
            VStack(alignment: .leading, spacing: 4) {{
                // TODO: Customize item display
                Text(item.title)
                    .font(.headline)
                Text(item.subtitle)
                    .font(.subheadline)
                    .foregroundColor(.secondary)
            }}
            Spacer()
            Image(systemName: "chevron.right")
                .foregroundColor(.secondary)
        }}
        .padding(.vertical, 8)
    }}

    // MARK: - Empty State

    private var emptyStateView: some View {{
        VStack(spacing: 16) {{
            Image(systemName: "tray")
                .font(.system(size: 60))
                .foregroundColor(.secondary)
            Text("No items yet")
                .font(.headline)
            Text("Pull to refresh or add new items")
                .font(.subheadline)
                .foregroundColor(.secondary)
        }}
        .frame(maxWidth: .infinity, maxHeight: .infinity)
    }}

    // MARK: - Loading View

    private var loadingView: some View {{
        ZStack {{
            Color.black.opacity(0.3)
                .edgesIgnoringSafeArea(.all)

            VStack(spacing: 20) {{
                ProgressView()
                    .scaleEffect(1.5)
                Text("Loading...")
                    .foregroundColor(.white)
            }}
            .padding(40)
            .background(Color(.systemGray6))
            .cornerRadius(15)
        }}
    }}

    // MARK: - Refresh Button

    private var refreshButton: some View {{
        Button(action: {{
            viewModel.refresh()
        }}) {{
            Image(systemName: "arrow.clockwise")
        }}
    }}
}}

// MARK: - Preview

struct {class_name}View_Previews: PreviewProvider {{
    static var previews: some View {{
        {class_name}View()
    }}
}}'''

def generate_ios_viewmodel(class_name):
    """Generate iOS ViewModel code with Combine and helpful functions"""
    return f'''import Foundation
import Combine

// MARK: - Data Model

struct {class_name}Item: Identifiable, Codable {{
    let id: UUID
    var title: String
    var subtitle: String

    init(id: UUID = UUID(), title: String = "", subtitle: String = "") {{
        self.id = id
        self.title = title
        self.subtitle = subtitle
    }}
}}

// MARK: - ViewModel

class {class_name}ViewModel: ObservableObject {{

    // MARK: - Published Properties

    @Published var items: [{class_name}Item] = []
    @Published var selectedItem: {class_name}Item?
    @Published var isLoading: Bool = false
    @Published var showError: Bool = false
    @Published var errorMessage: String = ""
    @Published var searchText: String = ""

    // MARK: - Private Properties

    private var cancellables = Set<AnyCancellable>()

    // TODO: Add your repository/service here
    // private let repository: {class_name}Repository

    // MARK: - Initialization

    init() {{
        setupSearchObserver()
    }}

    // MARK: - Data Loading

    /// Load data from repository or API
    func loadData() {{
        isLoading = true
        clearError()

        // TODO: Implement actual data loading
        // Simulating async operation
        DispatchQueue.main.asyncAfter(deadline: .now() + 1.0) {{ [weak self] in
            guard let self = self else {{ return }}

            // Sample data - replace with actual API call
            self.items = [
                {class_name}Item(title: "Sample 1", subtitle: "Description 1"),
                {class_name}Item(title: "Sample 2", subtitle: "Description 2"),
                {class_name}Item(title: "Sample 3", subtitle: "Description 3")
            ]

            self.isLoading = false
        }}

        /*
        // Example with Combine and repository:
        repository.fetchItems()
            .receive(on: DispatchQueue.main)
            .sink {{ [weak self] completion in
                self?.isLoading = false
                if case .failure(let error) = completion {{
                    self?.handleError(error)
                }}
            }} receiveValue: {{ [weak self] items in
                self?.items = items
            }}
            .store(in: &cancellables)
        */
    }}

    /// Refresh data
    func refresh() {{
        loadData()
    }}

    // MARK: - Item Management

    /// Select an item
    func selectItem(_ item: {class_name}Item) {{
        selectedItem = item
        // TODO: Handle item selection (e.g., navigate to detail view)
    }}

    /// Add a new item
    func addItem(title: String, subtitle: String) {{
        isLoading = true
        clearError()

        let newItem = {class_name}Item(title: title, subtitle: subtitle)

        // TODO: Implement actual save logic
        DispatchQueue.main.asyncAfter(deadline: .now() + 0.5) {{ [weak self] in
            self?.items.append(newItem)
            self?.isLoading = false
        }}

        /*
        // Example with repository:
        repository.save(newItem)
            .receive(on: DispatchQueue.main)
            .sink {{ [weak self] completion in
                self?.isLoading = false
                if case .failure(let error) = completion {{
                    self?.handleError(error)
                }}
            }} receiveValue: {{ [weak self] savedItem in
                self?.items.append(savedItem)
            }}
            .store(in: &cancellables)
        */
    }}

    /// Delete items at specified indices
    func deleteItems(at offsets: IndexSet) {{
        isLoading = true
        clearError()

        // TODO: Implement actual delete logic
        DispatchQueue.main.asyncAfter(deadline: .now() + 0.5) {{ [weak self] in
            self?.items.remove(atOffsets: offsets)
            self?.isLoading = false
        }}

        /*
        // Example with repository:
        let itemsToDelete = offsets.map {{ items[$0] }}
        repository.delete(itemsToDelete)
            .receive(on: DispatchQueue.main)
            .sink {{ [weak self] completion in
                self?.isLoading = false
                if case .failure(let error) = completion {{
                    self?.handleError(error)
                }}
            }} receiveValue: {{ [weak self] _ in
                self?.items.remove(atOffsets: offsets)
            }}
            .store(in: &cancellables)
        */
    }}

    /// Update an existing item
    func updateItem(_ item: {class_name}Item) {{
        isLoading = true
        clearError()

        // TODO: Implement actual update logic
        DispatchQueue.main.asyncAfter(deadline: .now() + 0.5) {{ [weak self] in
            if let index = self?.items.firstIndex(where: {{ $0.id == item.id }}) {{
                self?.items[index] = item
            }}
            self?.isLoading = false
        }}
    }}

    // MARK: - Search

    /// Setup search text observer
    private func setupSearchObserver() {{
        $searchText
            .debounce(for: .milliseconds(300), scheduler: DispatchQueue.main)
            .sink {{ [weak self] searchText in
                self?.performSearch(searchText)
            }}
            .store(in: &cancellables)
    }}

    /// Perform search with given query
    private func performSearch(_ query: String) {{
        guard !query.isEmpty else {{
            loadData()
            return
        }}

        // TODO: Implement actual search logic
        let filtered = items.filter {{
            $0.title.localizedCaseInsensitiveContains(query) ||
            $0.subtitle.localizedCaseInsensitiveContains(query)
        }}
        items = filtered
    }}

    // MARK: - Error Handling

    /// Handle errors
    private func handleError(_ error: Error) {{
        errorMessage = error.localizedDescription
        showError = true
        // TODO: Add logging
        print("Error in {class_name}ViewModel: \\(error.localizedDescription)")
    }}

    /// Clear error state
    func clearError() {{
        showError = false
        errorMessage = ""
    }}

    // MARK: - Helper Methods

    /// Reset to initial state
    func reset() {{
        items = []
        selectedItem = nil
        searchText = ""
        clearError()
    }}
}}'''
