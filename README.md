# Refreshing circuit breaker pattern

A circuit breaker is not about retrying a function but about deciding whether a service should be called at all. It tracks failures over time, and once failures reach a threshold (`fail_max`), it opens the circuit and stops further calls, causing fast failures instead of wasting resources.

Because failures reset on success, the behavior effectively becomes “failures without recovery in between,” which feels like consecutive failures in practice. When the circuit is open, all calls are blocked for a period (`reset_timeout`) to prevent stressing a failing service.

After the timeout, the breaker enters a half-open state where it allows a controlled test request. If that request succeeds, the circuit closes and normal operation resumes; if it fails, the circuit opens again. This mechanism ensures safe recovery without blindly resuming full traffic.
