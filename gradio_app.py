import gradio as gr
import requests
import traceback

# API URL for FastAPI
API_URL = "http://0.0.0.0:8000/query"

# Enhanced chatbot interface function
def chatbot_interface(question):
    """
    Send query to FastAPI backend and process the response.
    
    Args:
        question (str): User's input question
    
    Returns:
        tuple: Separated answer, sources
    """
    if not question or question.strip() == "":
        return (
            "Please enter a valid question.", 
            "No sources available.", 
        )
    
    payload = {"question": question}
    try:
        response = requests.post(API_URL, json=payload)
        
        if response.status_code == 200:
            data = response.json()
            
            
            # Return separate values for Gradio
            return data.get('answer', 'No response generated.')
            
        else:
            return (
                "Error: Could not process your request.", 
                "", 

            )
    except Exception as e:
        return (
            f"Error: {str(e)}", 
            "", 
        )

# Custom CSS for a modern, sleek design
custom_css = """
.gradio-container {
    background-color: #f4f4f8;
    font-family: 'Inter', 'Helvetica Neue', Arial, sans-serif;
}
.main {
    max-width: 800px;
    margin: 0 auto;
    padding: 20px;
    background-color: black;
    box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    border-radius: 12px;
}
.header {
    text-align: center;
    color: #2c3e50;
    margin-bottom: 20px;
}
.ask-button {
    background-color: #3498db !important;
    color: white !important;
    border: none !important;
    border-radius: 8px !important;
    transition: background-color 0.3s ease !important;
}
.ask-button:hover {
    background-color: #2980b9 !important;
}
.textbox {
    border-radius: 8px !important;
    border: 1px solid #ddd !important;
}
.sources-box {
    background-color: #f9f9fc;
    border-radius: 8px;
    padding: 10px;
    margin-top: 10px;
    font-size: 0.9em;
    color: #495057;
    color: #34495e !important;
    font-weight: 500;
}


.examples h4 {
    color: #2c3e50 !important;
}

.example {
    color: #34495e !important;
    font-weight: 500;
}
.examples h4 {
    color: #2c3e50 !important; /* Example title color */
}

.example {
    color: #34495e !important; /* Example text color */
    font-weight: 500;
}

"""

# Gradio UI setup with enhanced design
with gr.Blocks(css=custom_css, theme=gr.themes.Soft()) as demo:
    # Header
    gr.Markdown("## 📄 PDF Intelligence Chatbot", elem_classes="header")
    
    # Main chat interface
    with gr.Row():
        with gr.Column(scale=4):
            # Question input
            question = gr.Textbox(
                label="Ask a Question", 
                placeholder="What would you like to know about the document?",
                elem_classes="textbox"
            )
        
        with gr.Column(scale=1, min_width=100):
            # Ask button
            ask_button = gr.Button("Ask", elem_classes="ask-button")
    
    # Response area
    with gr.Row():
        with gr.Column():
            # Answer output
            answer = gr.Textbox(
                label="Chatbot Response", 
                interactive=False,
                elem_classes="textbox"
            )
    
    # Button click event
    ask_button.click(
        chatbot_interface, 
        inputs=[question], 
        outputs=[answer]
    )

    # Optional: Add some default examples
    gr.Examples(
        examples=[
            "What is the main topic of this document?", 
            "Can you summarize the key points?", 
            "What are the most important details?"
        ],
        inputs=[question],
        fn=chatbot_interface,
        outputs=[answer]
    )

if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0",  # Make accessible on local network
        server_port=7860,
        share=True  # Optional: create a public link
    )