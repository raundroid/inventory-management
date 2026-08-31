"""
Tests for reports API endpoints.
"""
import pytest


class TestReportsEndpoints:
    """Test suite for reports-related endpoints."""

    def test_get_quarterly_reports(self, client):
        """Test getting quarterly performance reports."""
        response = client.get("/api/reports/quarterly")
        assert response.status_code == 200

        data = response.json()
        assert isinstance(data, list)
        assert len(data) > 0

        first = data[0]
        assert "quarter" in first
        assert "total_orders" in first
        assert "total_revenue" in first
        assert "avg_order_value" in first
        assert "fulfillment_rate" in first

    def test_quarterly_sorted_by_quarter(self, client):
        """Quarterly results should be returned in quarter order."""
        data = client.get("/api/reports/quarterly").json()
        quarters = [row["quarter"] for row in data]
        assert quarters == sorted(quarters)

    def test_get_monthly_trends(self, client):
        """Test getting month-over-month trends."""
        response = client.get("/api/reports/monthly-trends")
        assert response.status_code == 200

        data = response.json()
        assert isinstance(data, list)
        assert len(data) > 0

        first = data[0]
        assert "month" in first
        assert "order_count" in first
        assert "revenue" in first

    def test_monthly_trends_sorted_by_month(self, client):
        """Monthly results should be returned in chronological order."""
        data = client.get("/api/reports/monthly-trends").json()
        months = [row["month"] for row in data]
        assert months == sorted(months)

    def test_quarterly_respects_month_filter(self, client):
        """Filtering by a single month should leave only that quarter."""
        response = client.get("/api/reports/quarterly?month=2025-02")
        assert response.status_code == 200

        data = response.json()
        assert len(data) == 1
        assert data[0]["quarter"] == "Q1-2025"

    def test_quarterly_respects_quarter_filter(self, client):
        """Filtering by a quarter should leave only that quarter."""
        data = client.get("/api/reports/quarterly?month=Q3-2025").json()
        assert len(data) == 1
        assert data[0]["quarter"] == "Q3-2025"

    def test_monthly_trends_respects_month_filter(self, client):
        """Filtering by a single month should leave only that month."""
        data = client.get("/api/reports/monthly-trends?month=2025-05").json()
        assert len(data) == 1
        assert data[0]["month"] == "2025-05"

    def test_reports_respect_warehouse_and_category_filters(self, client):
        """Filtered report totals should match the filtered orders feed."""
        query = "warehouse=Tokyo&category=Sensors"
        orders = client.get(f"/api/orders?{query}").json()
        expected_revenue = sum(o["total_value"] for o in orders)

        monthly = client.get(f"/api/reports/monthly-trends?{query}").json()
        report_revenue = sum(m["revenue"] for m in monthly)
        assert abs(report_revenue - expected_revenue) < 0.01

        quarterly = client.get(f"/api/reports/quarterly?{query}").json()
        quarterly_revenue = sum(q["total_revenue"] for q in quarterly)
        assert abs(quarterly_revenue - expected_revenue) < 0.01

    def test_reports_handle_empty_filter_result(self, client):
        """A filter combination with no matching orders returns an empty list."""
        query = "warehouse=Tokyo&month=Q1-2025&status=Backordered&category=Power Supplies"
        assert client.get(f"/api/reports/quarterly?{query}").json() == []
        assert client.get(f"/api/reports/monthly-trends?{query}").json() == []

    def test_quarterly_fulfillment_rate_in_range(self, client):
        """Fulfillment rate is a percentage between 0 and 100."""
        for row in client.get("/api/reports/quarterly").json():
            assert 0 <= row["fulfillment_rate"] <= 100
