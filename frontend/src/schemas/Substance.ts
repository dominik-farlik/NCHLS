import type {Property} from "./Property.js";
import type {SubstanceDepartment} from "./SubstanceDepartment.ts";
import type {HazardCategory} from "./HazardCategory.js";

export interface SubstanceRead {
    id: number;
    name: string;
    mixture: boolean;
    physical_form_name?: string;
    unit_name?: string;
    properties?: Property[];
    sds_revision_year?: number;
    note?: string;
    water_toxicity_ec50?: string;
    manufacturer?: string;
    code?: string;
    company_id?: number;
    sds?: string;
    releases_chlorine: boolean;
    departments: SubstanceDepartment[];
    hazard_category: HazardCategory[];
}

export interface SubstanceCreate {
    name: string;
    mixture: boolean;
    physical_form_name?: string;
    unit_name?: string;
    property_ids?: number[];
    sds_revision_year?: number;
    note?: string;
    water_toxicity_ec50?: string;
    manufacturer?: string;
    code?: string;
    company_id?: number;
    sds?: string;
    releases_chlorine: boolean;
    hazard_category_ids: number[];
}

export interface SubstancePaginationRead {
    items: SubstanceRead[];
    total: number;
    limit: number;
    offset: number;
}