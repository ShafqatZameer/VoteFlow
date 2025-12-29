// Ballot form validation
document.addEventListener('DOMContentLoaded', function() {
    const form = document.getElementById('votingForm');
    
    if (form) {
        form.addEventListener('submit', function(e) {
            // Get all category sections
            const categories = document.querySelectorAll('.category-section');
            let allSelected = true;
            let emptyCategories = [];
            
            categories.forEach(function(category) {
                const categoryTitle = category.querySelector('.category-title').textContent;
                const radioInputs = category.querySelectorAll('.radio-input');
                let hasSelection = false;
                
                radioInputs.forEach(function(radio) {
                    if (radio.checked) {
                        hasSelection = true;
                    }
                });
                
                if (!hasSelection && radioInputs.length > 0) {
                    allSelected = false;
                    emptyCategories.push(categoryTitle);
                }
            });
            
            if (!allSelected) {
                e.preventDefault();
                alert('Please make a selection for all categories:\n\n' + emptyCategories.join('\n'));
                return false;
            }
            
            // Confirm submission
            const confirmed = confirm('Are you sure you want to submit your vote? You cannot change it after submission.');
            if (!confirmed) {
                e.preventDefault();
                return false;
            }
        });
    }
});
