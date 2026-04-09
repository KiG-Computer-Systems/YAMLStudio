import yaml

def validate_yaml(content: str):
    if not content.strip():
        return False, "YAML content is empty"
    try:
        data = yaml.safe_load(content)

        if not isinstance(data, (dict, list)):
            return False, "YAML must be a mapping or a list, not a scalar"

        if isinstance(data, dict) and not data:
            return False, "YAML mapping is empty"
        if isinstance(data, list) and not data:
            return False, "YAML list is empty"

        return True, None
    except yaml.YAMLError as e:
        return False, str(e)
    except Exception as e:
        return False, f"Unexpected error: {e}"
