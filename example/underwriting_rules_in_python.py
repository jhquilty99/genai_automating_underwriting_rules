from typing import Dict, Any, Tuple

def check_eligibility(applicant_data: Dict[str, Any]) -> Tuple[str, str]:
    """
    Evaluates an applicant's data against a set of insurance eligibility rules.

    The function checks the applicant's data against a series of rejection criteria.
    If any single criterion is met, the function immediately returns a 'Reject'
    status with the specific reason. If the applicant passes all checks, it
    returns an 'Approve' status.

    Args:
        applicant_data: A dictionary containing the applicant's information.
                        Keys represent specific data points (e.g., 'experience_years',
                        'vehicle_type'). Missing keys are handled gracefully with
                        default values.

    Returns:
        A tuple containing the eligibility status ('Approve' or 'Reject')
        and a corresponding message.
    """

    # --- Policy & Driver History Checks ---

    if applicant_data.get('continuous_insurance_years', 0) < 1:
        return ('Reject', 'Applicant has not had continuous auto insurance for at least one year.')

    if applicant_data.get('license_status') in ['suspended', 'revoked']:
        return ('Reject', "Driver's license is currently suspended or was revoked.")

    if applicant_data.get('past_coverage_issue', False):
        return ('Reject', 'Coverage has been cancelled, declined, or non-renewed in the past five years.')

    if applicant_data.get('required_fr44_sr22_past_5_years', False):
        return ('Reject', 'Applicant has been required to file an FR-44 or SR-22 in the past five years.')

    if applicant_data.get('major_moving_violations_past_7_years', 0) > 0:
        return ('Reject', 'Operator has a major moving violation in the past seven years.')

    if applicant_data.get('lifetime_dui_count', 0) > 1:
        return ('Reject', 'Operator has more than one DUI in their lifetime.')

    if applicant_data.get('spouse_in_household', False) and not applicant_data.get('spouse_is_rated_driver', True):
        return ('Reject', 'A licensed spouse in the household is not listed as a rated driver.')

    if (applicant_data.get('license_country') not in ['USA', 'Canada'] and
            applicant_data.get('us_license_years', 0) < 3 and
            not applicant_data.get('has_official_driving_record', False)):
        return ('Reject', 'Foreign-licensed operator has less than 3 years with a U.S. license and no official driving record.')

    # --- Accidents & Claims Checks ---

    experience_years = applicant_data.get('experience_years', 0)
    at_fault_accidents_3_years = applicant_data.get('at_fault_accidents_past_3_years', 0)
    minor_violations_3_years = applicant_data.get('minor_violations_past_3_years', 0)

    if experience_years >= 5:
        if at_fault_accidents_3_years > 1:
            return ('Reject', 'Operator with 5+ years experience has more than one at-fault accident in the past 3 years.')
        if minor_violations_3_years > 2:
            return ('Reject', 'Operator with 5+ years experience has more than two minor moving violations in the past 3 years.')
    else:  # experience_years < 5
        if at_fault_accidents_3_years > 1 or minor_violations_3_years > 1:
            return ('Reject', 'Operator with less than 5 years experience has more than one at-fault accident or minor moving violation.')

    if applicant_data.get('paid_claims_past_5_years', 0) > 3:
        return ('Reject', 'Total paid claims in the past 5 years exceed three.')

    comp_losses = applicant_data.get('comprehensive_losses_count', 0)
    vehicles_with_comp = applicant_data.get('insured_vehicles_with_comp_count', 0)
    if comp_losses > vehicles_with_comp:
        return ('Reject', 'Number of comprehensive losses exceeds the number of vehicles with that coverage.')

    # --- Vehicle Type & Condition Checks ---

    if any([applicant_data.get('vehicle_is_gray_market', False),
            applicant_data.get('vehicle_is_kit_car', False),
            applicant_data.get('vehicle_is_replica', False)]):
        return ('Reject', 'Vehicle is a "gray market," "kit," or "replica" car.')

    ineligible_vehicle_categories = [
        'atv', 'dune_buggy', 'golf_cart', 'snowmobile', 'motorcycle'
    ]
    if applicant_data.get('vehicle_category') in ineligible_vehicle_categories:
        return ('Reject', 'Vehicle type (e.g., ATV, motorcycle) is ineligible.')

    gvwr = applicant_data.get('gvwr', 0)
    is_motor_home = applicant_data.get('is_motor_home', False)
    vehicle_use = applicant_data.get('vehicle_use', 'personal')

    if vehicle_use == 'non-farm' and gvwr >= 15000 and not is_motor_home:
        return ('Reject', 'Non-farm use vehicle GVWR is 15,000 lbs or more.')

    if vehicle_use == 'farm' and gvwr > 26000:
        return ('Reject', 'Farm use vehicle GVWR is over 26,000 lbs.')

    if applicant_data.get('vehicle_type') == 'utility_trailer' and applicant_data.get('trailer_length_feet', 0) > 26:
        return ('Reject', 'Utility trailer is over 26 feet in length.')

    if applicant_data.get('license_state') != 'VA' or applicant_data.get('has_dealer_license', False):
        return ('Reject', 'Vehicle is not licensed in Virginia or is operated under a dealer license.')

    if applicant_data.get('months_garaged_out_of_state', 0) >= 3 and not applicant_data.get('is_student_at_college', False):
        return ('Reject', 'Vehicle is garaged out of state for three or more months (and owner is not a student).')

    # --- Vehicle Use Checks ---

    if applicant_data.get('used_for_racing', False):
        return ('Reject', 'Vehicle is used for racing.')

    if applicant_data.get('used_for_delivery', False):
        return ('Reject', 'Vehicle is used for delivery.')

    if applicant_data.get('used_for_carsharing', False):
        return ('Reject', 'Vehicle is used for peer-to-peer carsharing.')

    if applicant_data.get('used_for_tnc', False) and not applicant_data.get('has_tnc_endorsement', False):
        return ('Reject', 'Vehicle used for a TNC without the required endorsement.')

    if applicant_data.get('used_for_taxi', False):
        return ('Reject', 'Vehicle is used as a taxi or for passenger service.')

    if applicant_data.get('carpool_payment_type') == 'pay_to_ride':
        return ('Reject', 'Vehicle is used for a carpool where passengers pay to ride.')

    if applicant_data.get('is_trailer_for_business', False):
        return ('Reject', 'Trailer is used for business purposes.')

    if is_motor_home and applicant_data.get('motor_home_use') in ['business', 'commuting']:
        return ('Reject', 'Motor home is used for business or commuting.')

    disallowed_equipment = {'crane', 'boom', 'hoist', 'man-lift'}
    truck_equipment = set(applicant_data.get('truck_special_equipment', []))
    if (applicant_data.get('vehicle_type') == 'truck' and
            (disallowed_equipment.intersection(truck_equipment) or
             applicant_data.get('truck_used_for_towing_or_plowing', False))):
        return ('Reject', 'Truck is equipped with disallowed equipment or used for towing/snowplowing.')

    # --- Final Approval ---
    return ('Approve', 'Applicant meets all minimum criteria')