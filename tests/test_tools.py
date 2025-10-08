import sqlalchemy


def test_ap_engine_creation(fxd_ap_engine):
    assert type(fxd_ap_engine) is sqlalchemy.engine.Engine


def test_bc_engine_creation(fxd_bc_engine):
    assert type(fxd_bc_engine) is sqlalchemy.engine.Engine
