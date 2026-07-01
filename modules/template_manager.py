# modules/template_manager.py

def get_template_style(template_name):
    """
    Returns styling configuration for selected template
    """

    templates = {
        "Professional": {
            "title_color": "#0B3D91",
            "heading_color": "#1F2937",
            "font": "Helvetica-Bold",
            "line_color": "#0B3D91"
        },

        "Modern": {
            "title_color": "#10B981",
            "heading_color": "#111827",
            "font": "Helvetica",
            "line_color": "#10B981"
        },

        "Minimal": {
            "title_color": "#000000",
            "heading_color": "#444444",
            "font": "Times-Roman",
            "line_color": "#888888"
        }
    }

    return templates.get(template_name, templates["Professional"])


def get_available_templates():
    """
    Returns list of available templates
    """

    return [
        "Professional",
        "Modern",
        "Minimal"
    ]


def get_template_description(template_name):

    descriptions = {
        "Professional":
            "Best for Software Engineers, Corporate Jobs and Internships.",

        "Modern":
            "Clean modern design with highlighted sections.",

        "Minimal":
            "Simple ATS-friendly resume with minimal styling."
    }

    return descriptions.get(
        template_name,
        "Standard Resume Template"
    )