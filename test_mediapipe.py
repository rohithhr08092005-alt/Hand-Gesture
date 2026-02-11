try:
    import mediapipe.solutions as solutions
    print('mediapipe.solutions module exists')
    print(dir(solutions))
except ImportError as e:
    print(f'Import Error: {e}')
except AttributeError as e:
    print(f'Attribute Error: {e}')
except Exception as e:
    print(f'Error: {e}')
