import os

directory = r"d:\solar\itech renewables website"
files = [f for f in os.listdir(directory) if f.endswith('.html')]

insert_html = """
        <!-- What Happens After You Contact Us -->
        <div class="mb-16 bg-white/5 rounded-2xl p-8 border border-white/10 mt-8">
            <h4 class="font-heading font-semibold text-xl mb-8 tracking-wide text-accent-green text-center">What Happens After You Contact Us?</h4>
            <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
                <div class="flex items-start">
                    <div class="flex-shrink-0 w-8 h-8 rounded-full bg-accent-green text-secondary-blue flex items-center justify-center font-bold mr-4 mt-1">1</div>
                    <p class="text-gray-300 text-sm">Our solar advisor connects with you within 24 hours</p>
                </div>
                <div class="flex items-start">
                    <div class="flex-shrink-0 w-8 h-8 rounded-full bg-accent-green text-secondary-blue flex items-center justify-center font-bold mr-4 mt-1">2</div>
                    <p class="text-gray-300 text-sm">Free site visit and energy audit scheduled at your convenience</p>
                </div>
                <div class="flex items-start">
                    <div class="flex-shrink-0 w-8 h-8 rounded-full bg-accent-green text-secondary-blue flex items-center justify-center font-bold mr-4 mt-1">3</div>
                    <p class="text-gray-300 text-sm">Customised system design and detailed quotation presented</p>
                </div>
                <div class="flex items-start">
                    <div class="flex-shrink-0 w-8 h-8 rounded-full bg-accent-green text-secondary-blue flex items-center justify-center font-bold mr-4 mt-1">4</div>
                    <p class="text-gray-300 text-sm">Financial analysis, ROI, and subsidy options explained</p>
                </div>
                <div class="flex items-start">
                    <div class="flex-shrink-0 w-8 h-8 rounded-full bg-accent-green text-secondary-blue flex items-center justify-center font-bold mr-4 mt-1">5</div>
                    <p class="text-gray-300 text-sm">Agreement, procurement, and installation commenced</p>
                </div>
                <div class="flex items-start">
                    <div class="flex-shrink-0 w-8 h-8 rounded-full bg-accent-green text-secondary-blue flex items-center justify-center font-bold mr-4 mt-1">6</div>
                    <p class="text-gray-300 text-sm">Net metering, commissioning, and handover with app access</p>
                </div>
            </div>
        </div>
"""

target = '<div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">'

for file in files:
    path = os.path.join(directory, file)
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    footer_idx = content.find('<footer')
    if footer_idx != -1:
        target_idx = content.find(target, footer_idx)
        if target_idx != -1:
            if "What Happens After You Contact Us" not in content:
                insert_pos = target_idx + len(target)
                new_content = content[:insert_pos] + insert_html + content[insert_pos:]
                with open(path, 'w', encoding='utf-8') as f:
                    f.write(new_content)
                print(f"Updated footer in {file}")
