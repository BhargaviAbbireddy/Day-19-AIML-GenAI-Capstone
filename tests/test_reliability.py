import time
import unittest

from src.reliability import CircuitBreaker


class TestCircuitBreaker(unittest.TestCase):

    def test_initial_state_is_closed(self):
        breaker = CircuitBreaker()
        self.assertEqual(breaker.get_state(), "CLOSED")
        self.assertTrue(breaker.allow_request())

    def test_opens_after_three_failures(self):
        breaker = CircuitBreaker(failure_threshold=3)

        breaker.record_failure()
        breaker.record_failure()
        breaker.record_failure()

        self.assertEqual(breaker.get_state(), "OPEN")
        self.assertFalse(breaker.allow_request())

    def test_success_resets_circuit(self):
        breaker = CircuitBreaker(failure_threshold=3)

        breaker.record_failure()
        breaker.record_success()

        self.assertEqual(breaker.get_state(), "CLOSED")
        self.assertTrue(breaker.allow_request())

    def test_recovers_after_timeout(self):
        breaker = CircuitBreaker(
            failure_threshold=1,
            recovery_timeout=0.1
        )

        breaker.record_failure()
        self.assertEqual(breaker.get_state(), "OPEN")

        time.sleep(0.2)

        self.assertTrue(breaker.allow_request())
        self.assertEqual(breaker.get_state(), "HALF_OPEN")

        breaker.record_success()
        self.assertEqual(breaker.get_state(), "CLOSED")


if __name__ == "__main__":
    unittest.main()
