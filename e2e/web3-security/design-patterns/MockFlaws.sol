// MOCK CONTRACT FOR TESTING ONLY
contract MockFlaws {
    uint256 public balance;
    
    // Design Flaw: Shadowing
    uint256 public val;
    function shadow(uint256 val) public {
        this; // Shadowed
    }
    
    // Design Flaw: Race condition (Front-running)
    function commitValue(uint256 value) public {
        // Simple front-runnable pattern
    }
}
