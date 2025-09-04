# signal_t_test
Django signals are executed in the same thread and within the same database transaction as the caller. In this the output shows that signal handler created a log ot rolled back when the transction rolled back.
