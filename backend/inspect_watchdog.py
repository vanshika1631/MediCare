import watchdog, sys, inspect
try:
    import watchdog.events as ev
except Exception as e:
    print('ERROR importing watchdog.events:', e)
    sys.exit(1)

print('Python executable:', sys.executable)
print('watchdog module file:', watchdog.__file__)
print('watchdog.events file:', ev.__file__)
print('\nHas EVENT_TYPE_OPENED:', hasattr(ev, 'EVENT_TYPE_OPENED'))

names = [n for n in dir(ev) if not n.startswith('_')]
print('\nAttributes count:', len(names))
print(', '.join(names))

# Print top of source for reference
try:
    src = inspect.getsource(ev)
    print('\n--- first 200 lines of watchdog.events ---')
    print('\n'.join(src.splitlines()[:200]))
except Exception as e:
    print('Could not get source:', e)
