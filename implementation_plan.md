# Fix Deployment & Dependency Issues

## Problem
1. **Protobuf Conflict**: User reported `TypeError: Descriptors cannot be created directly`. This is caused by `protobuf` version > 3.20 being incompatible with the installed TensorFlow definition.
2. **TensorFlow Size**: Standard `tensorflow` is too heavy for cloud deployment.
3. **Structure**: Nesting `app.py` complicates imports.

## Proposed Changes

### Configuration
#### [MODIFY] [requirements.txt](file:///e:/food-healthy/requirements.txt)
- Change `tensorflow` to `tensorflow-cpu`.
- Add `protobuf<=3.20.3` to forcibly resolve the version conflict.
- Pin other dependencies for stability.

### Project Structure
#### [MOVE] [app.py](file:///e:/food-healthy/web_app/app.py) -> [app.py](file:///e:/food-healthy/app.py)
- Move main file to root.
- Update imports in `app.py` to remove path hacking.

## Verification
- Run `pip install -r requirements.txt`.
- Run `streamlit run app.py` and verify `inference` module loads without `protobuf` errors.
