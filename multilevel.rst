Profile Elements for Multi-Level Modeling
=========================================

Multi-Level Modeling in UML Class Diagrams
------------------------------------------

Class Stereotypes
-----------------

.. figure:: diagrams/profile/multilevel-classes.svg
   :align: center

   Fragment of the OntoUML Profile that defines class stereotypes for modeling higher-order types.


OntoUMLClass
~~~~~~~~~~~~

This subsection complements below by providing details on the representation of higher-order classes, i.e., OntoUML classes that include types among their instances. This subsection presents constraints specific to the representation of higher-order classes, but all preceding constraints applicable to OntoUML classes remain valid for higher-order ones.

order
^^^^^

An unlimited natural number that determines the classification level of the decorated class in a multi-level classification scheme.

A value of ``1`` indicates a first-order class, i.e., a class whose instances are exclusively individuals (e.g., *Person* whose instances include *Bob* and *Eva*); A value of ``2`` indicates a second-order class, i.e., a class whose instances are exclusively first-order classes (e.g., *Organization Type* whose instances include *Non-Profit Organization* and *Governmental Organization*); and so forth. A value of ``*`` indicates an *orderless class*, i.e., a class whose instances are not confined to a single classification level (e.g., *Discovered Item* whose instances include the planet *Pluto* and the owl species *Strix butleri*).

isPowertype
^^^^^^^^^^^

A boolean that identifies a class whose extension is composed of its base type and every specialization of it, including both direct and indirect specializations of the base type.

Examples include *Hazardous Situation Type* whose instances include the first-order type *Hazardous Situation* and specializations of it (e.g., *Chemical Exposure Situation*, *Radiation Exposure Situation*, *Vehicle Operation Under the Influence Situation*).

The representation of base types in models is discussed below.

Constraints
^^^^^^^^^^^

An OntoUML class restricted solely to types must have an order greater than one (to represent an ordered type) or unbound (to represent an orderless type).

.. code-block:: text

   context OntoUMLClass
   inv exclusiveTypeNatureImpliesHighOrderOrOrderless:
       self.restrictedTo->forAll(n | n = OntologicalNature::TYPE)
       implies
       (self.order > 1 or self.order = *)

An OntoUML class restricted solely to some combination of type and some other nature must have an unbound order value (to represent an orderless type).

.. code-block:: text

   context OntoUMLClass
   inv mixedTypeNatureImpliesOrderless:
       (
           self.restrictedTo->size() > 1
           and
           self.restrictedTo->exists(n | n = OntologicalNature::TYPE)
       )
       implies
       self.order = *

An OntoUML class restricted solely to some combination of type and some other nature cannot be a Cardelli powertype.

.. code-block:: text

   context OntoUMLClass
   inv mixedTypeNatureImpliesIsPowertypeFalse:
       (
           self.restrictedTo->size() > 1
           and
           self.restrictedTo->exists(n | n = OntologicalNature::TYPE)
       )
       implies
       self.isPowertype = false

An OntoUML class can only specialize another of the same order or of an unbound order.

.. code-block:: text

   context Generalization
   inv orderCompatibleSpecialization:
     (
       self.general.oclIsKindOf(OntoUMLClass)
       and
       self.specific.oclIsKindOf(OntoUMLClass)
     )
     implies
     (
       self.general.oclAsType(OntoUMLClass).order = self.specific.oclAsType(OntoUMLClass).order
       or
       self.general.oclAsType(OntoUMLClass).order = *
     )

An OntoUML class representing a first-order class must not include types among its restrictions.

.. code-block:: text

   context OntoUMLClass
   inv firstOrderRestrictions:
       self.order = 1
       implies
       not self.restrictedTo->exists(n | n = OntologicalNature::TYPE)

An OntoUML class representing an ordered class of second-order or higher must be restricted to types.

.. code-block:: text

   context OntoUMLClass
   inv secondOrderOrGreaterRestrictions:
       self.order > 1
       implies
       self.restrictedTo->forAll(n | n = OntologicalNature::TYPE)

An OntoUML class representing a Cardelli powertype must have an order greater than first-order or be an orderless class.

.. code-block:: text

   context OntoUMLClass
   inv powertypeOrderConstraint:
       self.isPowertype = true
       implies
       (self.order > 1 or self.order = -1)

«type»
~~~~~~

A class stereotyped as «type» is an ordered whose instances are types.

Examples include *Car Model*, *Species*, *Contract Type*, *Hazardous Situation Type*, and *Meteorological Event Type*.

Allowed Supertypes
^^^^^^^^^^^^^^^^^^

A «type» class can specialize classes decorated with any of:
«category», «mixin».

Allowed Subtypes
^^^^^^^^^^^^^^^^

A «type» class can be specialized by classes decorated with any of:
«subkind», «role», «historicalRole», «phase».

Constraints
^^^^^^^^^^^

A class decorated as «type» must have its ontological nature restricted to types and a specific order (i.e., orderless sortals are not admitted).

.. code-block:: text

   context type 
   inv typeOrderedAndRestrictedToType:
       self.order <> *
       and
       self.restrictedTo->forAll(n | n.oclAsType(NamedElement).name = 'TYPE')

Association Stereotypes
-----------------------

.. figure:: diagrams/profile/multilevel-associations.svg
   :align: center

   Fragment of the OntoUML Profile that defines association stereotypes for modeling higher-order types.


«instantiation»
~~~~~~~~~~~~~~~

An association stereotyped as «instantiation» is one whose instances connect instances of a base type to a instance of a high-order type representing the instantiation of the former to the latter.

Examples include the instantiation between an individual tree and an instance of *Tree Species* (e.g., *Apricot* or *American Elm*), and the instantiation between an individual hazardous situation and an instance of *Hazardous Situation Type* (e.g., *Chemical Exposure Situation* or *Radiation Exposure Situation*), as shown in the figure. In these examples, every individual tree must be connected to exactly one instance of *Tree Species* through an instance of the «instantiation» association, while every individual hazardous situation must be connected to at least one instance of *Hazardous Situation Type*, which includes *Hazardous Situation* itself.

.. figure:: diagrams/instantiation.svg
   :align: center

   Example of an OntoUML diagram depicting two cases of the «instantiation» stereotype in use.

Allowed Ends
^^^^^^^^^^^^

- **Base Type End:** the type of the base type end must be an OntoUML class.

- **Higher-Order Type End:** the type of the higher-order type end must be a class whose instances are types themselves, i.e., whose ``restrictedTo`` is equal to ``OntologicalNature::TYPE``) and whose ``order`` is equal to or greater than 2.

Constraints
^^^^^^^^^^^

An association stereotyped as «instantiation» must have the higher-order type end connected to an OntoUML class that has ``restrictedTo`` set to ``TYPE``.

.. code-block:: text

   context instantiation
   inv instantiationHigherOrderEndRestrictedToType:
       let t : Type = self.memberEnd->at(2).type in
       self.memberEnd->size() = 2
       and t.oclIsKindOf(OntoUMLClass)
       and t.oclAsType(OntoUMLClass).restrictedTo->forAll(n | n = OntologicalNature::TYPE)

An association stereotyped as «instantiation» must have the higher-order type end connected to an OntoUML class that has ``order`` greater than the order of the OntoUML class connected to the base type end by exactly one, or set to ``*``.

.. code-block:: text

   context instantiation
   inv instantiationOrderConstraint:
       let b : Type = self.memberEnd->at(1).type in
       let h : Type = self.memberEnd->at(2).type in
       self.memberEnd->size() = 2
       and b.oclIsKindOf(OntoUMLClass)
       and h.oclIsKindOf(OntoUMLClass)
       and
       (
           if b.oclAsType(OntoUMLClass).order = * then
               h.oclAsType(OntoUMLClass).order = *
           else
               h.oclAsType(OntoUMLClass).order = *
               or h.oclAsType(OntoUMLClass).order = b.oclAsType(OntoUMLClass).order + 1
           endif
       )

An association stereotyped as «instantiation» must have the base type end multiplicity set to ``0..*``.

.. code-block:: text

   context instantiation
   inv instantiationBaseTypeEndMultiplicity:
       let b : Property = self.memberEnd->at(1) in
       self.memberEnd->size() = 2
       and b.lower = 0
       and b.upper = *

An association stereotyped as «instantiation» with the higher-order type end connected to an OntoUML class that has ``isPowertype`` set to ``TRUE`` must have that end's multiplicity set to ``1..*``.

.. code-block:: text

   context instantiation
   inv instantiationPowertypeEndMultiplicity:
       let h : Property = self.memberEnd->at(2) in
       self.memberEnd->size() = 2
       and h.type.oclIsKindOf(OntoUMLClass)
       and
       (
           h.type.oclAsType(OntoUMLClass).isPowertype = true
           implies
           (h.lower = 1 and h.upper = *)
       )

Semantic Variation Points
-------------------------

Generalization Sets
~~~~~~~~~~~~~~~~~~~

This profile introduces additional constraints to the usage of the powertype meta-property in generalization sets.

The powertype meta-property identifies the classifier instantiated by the specific classifier of every generalization in the generation set. Examples include the *Tree Species* whose extension includes *Sugar Maple*, *Apricot*, *American Elm*, and *Saguaro* (see the figure).

.. figure:: diagrams/powertype.svg
   :align: center

   Revisiting UML's powertype example with OntoUML.

In OntoUML, this meta property type is restricted to high-order types that have tagged values ``restrictedTo`` set to ``TYPE``, ``isPowertype`` set to ``false``, and an association stereotyped as «instantiation» connected to the general classifier in the generalization set. This constraint is exemplified in the figure through the type *Tree Species* and the «instantiation» association connected to *Tree*. Additional constraints govern the semantical interaction between the multiplicity on the higher-order type end, and the ``complete``/``disjoint`` constraints in the generalization set, constraints that are summarized in the table. The semantics for each combination are as follows:

.. list-table:: Summary of the interaction between ``{complete}`` and ``{disjoint}`` and the multiplicity on the higher-order type end of an «instantiation» association.
   :header-rows: 1
   :stub-columns: 1

   * - Multiplicity
     - overlapping, incomplete
     - overlapping, complete
     - disjoint, incomplete
     - disjoint, complete
   * - ``0..*``
     - silent
     - invalid
     - non enumerated
     - invalid
   * - ``0..1``
     - invalid
     - invalid
     - silent
     - invalid
   * - ``1..*``
     - non enumerated
     - silent
     - non enumerated
     - non enumerated
   * - ``1``
     - invalid
     - invalid
     - non enumerated
     - enumerated

- *invalid*: the combination of multiplicity and generalization set constraints is forbidden.

- *enumerated*: according to the combination of multiplicity and generalization set constraints, every instance of the higher-order type is included in the generalization set.

- *non enumerated*: according to the combination of multiplicity and generalization set constraints, some instance of the higher-order type is not included in the generalization set.

- *silent*: according to the combination of multiplicity and generalization set constraints, it is not possible to infer whether every instance of the higher-order type is included in the generalization set.

Constraints
^^^^^^^^^^^

The powertype of a generalization set must be an OntoUML class that has ``restrictedTo`` set to ``TYPE``.

.. code-block:: text

   context GeneralizationSet
   inv generalizationSetPowertypeRestrictedToType:
       self.powertype->notEmpty()
       implies
       (
           self.powertype.oclIsKindOf(OntoUMLClass)
           and self.powertype.oclAsType(OntoUMLClass).restrictedTo->forAll(n | n = OntologicalNature::TYPE)
       )

The powertype of a generalization set must be an OntoUML class that has ``isPowertype`` set to ``FALSE``.

.. code-block:: text

   context GeneralizationSet
   inv generalizationSetPowertypeHasIsPowertypeFalse:
       self.powertype->notEmpty()
       implies
       (
           self.powertype.oclIsKindOf(OntoUMLClass)
           and self.powertype.oclAsType(OntoUMLClass).isPowertype = false
       )

The powertype of a generalization set must be connected to the general classifier of the set through an association stereotyped as «instantiation», with the general classifier at the base type end and the powertype at the higher-order type end.

.. code-block:: text

   context GeneralizationSet
   inv generalizationSetPowertypeConnectedByInstantiation:
       self.powertype->notEmpty()
       implies
       self.generalization->forAll(g |
           self.powertype.oclAsType(Class).ownedAttribute->exists(b |
               b.type = g.general
               and b.association->notEmpty()
               and b.association.oclIsKindOf(instantiation)
               and b.association.memberEnd->size() = 2
               and b.association.memberEnd->at(1) = b
               and b.association.memberEnd->at(2).type = self.powertype
           )
       )

A generalization set marked as ``complete`` whose powertype is connected by an association stereotyped as «instantiation» to the general classifier of the set must have the multiplicity on the higher-order type end of that association with a lower bound of at least ``1``.

A generalization set marked as ``overlapping`` whose powertype is connected by an association stereotyped as «instantiation» to the general classifier of the set must not have the multiplicity on the higher-order type end of that association with an upper bound of ``1``.
