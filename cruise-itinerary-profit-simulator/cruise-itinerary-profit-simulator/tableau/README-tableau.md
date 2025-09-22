1. Export the `dashboard_prep.prepare_for_tableau` dataframe to CSV (e.g. results_for_tableau.csv).
2. Open Tableau Desktop or Tableau Public and connect to the CSV.
3. Create a dashboard with:
   - Map of ports (use lat/lon from ports.csv) colored by average profit contribution.
   - Time-series of itinerary profit vs. month (show seasonality impact).
   - Parameter controls for duration and port fee modifiers (Tableau Parameters) so analysts can interactively adjust inputs; refresh CSV after re-running scenarios.
4. Add calculated fields to show profit per passenger, utilization, and port fee sensitivity.
