# Benign toy PE fixture

Place a tiny benign Windows executable (e.g. a helloworld PE you compiled
yourself, or `calc.exe` from a Windows VM you own) here as `hello.exe`.

The integration test ``test_recovery_pipeline.py`` skips when the file is
absent; do **not** commit real OS binaries to Git without verifying their
licence and distribution terms.
