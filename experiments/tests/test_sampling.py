from metricforge_exp.sampling import deterministic_sample, reservoir_sample


def test_sampling_is_seeded_and_stable() -> None:
    values = list(range(100))
    assert deterministic_sample(values, 10, 42) == deterministic_sample(values, 10, 42)
    assert reservoir_sample(iter(values), 10, 42) == reservoir_sample(iter(values), 10, 42)
    assert deterministic_sample(values, 10, 42) != deterministic_sample(values, 10, 43)